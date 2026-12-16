"""Measure how conditioning on repayment changes a recession comparison.

Run with Python 3.10+ and matplotlib. Inputs are nested sample averages
from the archived fiscal-rule simulations. No network or solver required.
"""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ALL = "all events"
REPAID = "repayment through t = +16"
RULES = ("no rule", "debt brake", "credit-spread brake", "market-spread brake")
QUARTERS = range(-8, 17)


def load(path):
    """Index the two samples and verify the event window and denominators."""
    data = {}
    sizes = {}
    with path.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            group = row["economy"], row["sample"]
            key = (*group, int(row["t"]))
            n, y = int(row["n_events"]), float(row["c_pct_Y"])
            if key in data or n <= 0 or not math.isfinite(y):
                raise ValueError(f"Invalid or duplicate observation at {key}")
            if sizes.setdefault(group, n) != n:
                raise ValueError(f"Event count changed within {group}")
            data[key] = n, y
    expected = {(r, s, t) for r in RULES for s in (ALL, REPAID) for t in QUARTERS}
    if set(data) != expected:
        raise ValueError("Expected two complete 25-quarter windows for each rule")
    return data


def complement(n, mean, k, subset_mean):
    """Recover the mean for the n-k episodes omitted by the repayment filter."""
    if not 0 < k < n:
        raise ValueError("The subset and its complement must both be nonempty")
    return (n * mean - k * subset_mean) / (n - k)


def summarize(data):
    for rule in RULES:
        n, trough = data[rule, ALL, 0]
        k, repaid = data[rule, REPAID, 0]
        full_change = trough - data[rule, ALL, -8][1]
        repaid_change = repaid - data[rule, REPAID, -8][1]
        default_change = complement(n, full_change, k, repaid_change)
        yield {
            "rule": rule, "events": n, "events_with_default": n - k,
            "excluded_pct": 100 * (n - k) / n,
            "all_change_pp": full_change,
            "repayment_change_pp": repaid_change,
            "default_change_pp": default_change,
            "selection_shift_pp": repaid_change - full_change,
        }


def plot(data, path):
    """Use identical scales so both groups and all four rules can be compared."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import MultipleLocator

    fig, axes = plt.subplots(2, 2, figsize=(10, 7), sharex=True, sharey=True)
    fig.subplots_adjust(left=.095, right=.965, top=.79, bottom=.19, hspace=.38, wspace=.13)
    fig.text(.063, .937, "Consumption around simulated recessions", size=19,
             weight="bold", color="#12354c")
    fig.text(.064, .892, "Private consumption as a share of quarterly output (%)",
             size=12, color="#405669")
    for ax, rule in zip(axes.flat, RULES):
        ax.axvline(0, color="#85929d", linewidth=1)
        for sample, label, color, style in [
            (ALL, "All episodes", "#075985", "-"),
            (REPAID, "Repayment through quarter +16", "#bf4d18", "--"),
        ]:
            series = [data[rule, sample, t][1] for t in QUARTERS]
            ax.plot(QUARTERS, series, style, label=label, lw=2.1, color=color)
            ax.scatter(0, series[8], color=color, s=22, zorder=4)
        ax.set_title(rule.capitalize(), loc="left", weight="bold", color="#12354c")
        ax.set_xticks(range(-8, 17, 4))
        ax.yaxis.set_major_locator(MultipleLocator(2))
        ax.grid(axis="y", color="#dce3e7", lw=.7)
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, colors="#415364", pad=5)
    fig.legend(*axes.flat[0].get_legend_handles_labels(), loc="upper left",
               bbox_to_anchor=(.055, .883), frameon=False, ncol=2)
    fig.text(.5, .102, "Quarters from the income trough", ha="center", size=11)
    fig.text(.063, .038, "Source: Jae Hoon Lee, archived JMP simulations. "
             "Eligible episodes differ across rules.", size=9, color="#405669")
    fig.savefig(path, dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    data = load(ROOT / "events.csv")
    results = list(summarize(data))
    with (ROOT / "comparison.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=results[0])
        writer.writeheader()
        for row in results:
            writer.writerow({k: round(v, 4) if isinstance(v, float) else v
                             for k, v in row.items()})
    plot(data, ROOT / "consumption.png")