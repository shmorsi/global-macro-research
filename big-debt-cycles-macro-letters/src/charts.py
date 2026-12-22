"""Generate 300-DPI institutional charts for Big Debt Cycles & Global Macro Letters."""
from __future__ import annotations

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
CHARTS = ROOT / "outputs" / "charts"
CHARTS.mkdir(parents=True, exist_ok=True)

NAVY, BLUE, RED, GOLD = "#0f2744", "#245987", "#b4322a", "#c28b2c"
plt.rcParams.update({
    "font.family": "sans-serif", "font.size": 9.2,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.25, "grid.linestyle": "--",
})


def build_charts() -> None:
    qdf = pd.read_csv(DATA / "debt_cycles_quarterly.csv", parse_dates=["date"]).set_index("date")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 3.5), dpi=300)
    sub = qdf.loc["1966-01-01":]
    ax1.plot(sub.index, sub["us_fed_debt_gdp"], color=RED, lw=2.0, label="US Federal Debt (% GDP)")
    ax1.plot(sub.index, sub["us_priv_credit_gdp"], color=NAVY, lw=2.0, label="US Private Non-Fin Credit (% GDP)")
    ax1.plot(sub.index, sub["ca_priv_credit_gdp"], color=GOLD, lw=2.0, ls="--", label="Canada Private Non-Fin Credit (% GDP)")
    ax1.set_title("Long-Term Debt Cycles: Sovereign vs. Private (% GDP)", fontweight="bold", color=NAVY, fontsize=9.5, pad=8)
    ax1.set_ylabel("Percent of GDP (%)")
    ax1.legend(frameon=False, fontsize=7.8, loc="upper left")

    gr = qdf["g_minus_r"].dropna().loc["1960-01-01":]
    ax2.fill_between(gr.index, gr, 0, where=(gr >= 0), color=BLUE, alpha=0.35, label="g > r (Debt-Stabilizing)")
    ax2.fill_between(gr.index, gr, 0, where=(gr < 0), color=RED, alpha=0.40, label="g < r (Debt-Compounding)")
    ax2.plot(gr.index, gr, color=NAVY, lw=1.2)
    ax2.axhline(0, color="black", lw=0.9)
    ax2.set_title("Dalio 'Beautiful Deleveraging' Spread (Nom. GDP g − 10Y r)", fontweight="bold", color=NAVY, fontsize=9.5, pad=8)
    ax2.set_ylabel("Percentage Points (pp)")
    ax2.legend(frameon=False, fontsize=8, loc="lower left")
    fig.tight_layout(w_pad=2.8)
    fig.savefig(CHARTS / "01_big_debt_cycles_g_minus_r.png", bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(10.5, 3.0), dpi=300)
    baa = qdf["baa_10y_spread_bps"].dropna()
    ax.plot(baa.index, baa, color=NAVY, lw=1.5, label=f"Moody's Baa − 10Y Treasury Spread (Latest: {baa.iloc[-1]:.0f} bps)")
    ax.axhline(baa.median(), color=GOLD, ls="--", lw=1.1, label=f"73-Year Median ({baa.median():.0f} bps)")
    ax.axhline(baa.quantile(0.90), color=RED, ls=":", lw=1.1, label=f"90th-Percentile Stress ({baa.quantile(0.90):.0f} bps)")
    ax.set_title("73-Year US Corporate Credit Spread Cycle (1953–2026): Moody's Baa − 10Y UST", fontweight="bold", color=NAVY)
    ax.set_ylabel("Spread (bps)")
    ax.legend(frameon=False, fontsize=8.2, loc="upper left")
    fig.tight_layout()
    fig.savefig(CHARTS / "02_credit_cycle_73y.png", bbox_inches="tight")
    plt.close(fig)
    print("Generated 2 debt & 73-year credit-cycle charts.")


if __name__ == "__main__":
    build_charts()
