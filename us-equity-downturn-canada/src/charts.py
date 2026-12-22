"""Generate institutional 300-DPI charts for the US Equity Downturn -> Canada Transmission Report."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = ROOT / "outputs"
CHARTS = OUT / "charts"
CHARTS.mkdir(parents=True, exist_ok=True)

NAVY = "#13294B"
TEAL = "#1B7A8C"
GOLD = "#C88A2B"
RED = "#A63446"
SLATE = "#5B6770"
GRID = "#E3E7EE"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": "#C7CFD9",
    "axes.linewidth": 0.7,
    "grid.color": GRID,
    "grid.linewidth": 0.6,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "axes.titlesize": 9.2,
    "axes.labelsize": 8.2,
})


def main() -> None:
    m = json.loads((OUT / "metrics.json").read_text())
    daily = pd.read_csv(DATA / "daily_market_data.csv", index_col=0, parse_dates=True)
    monthly = pd.read_csv(DATA / "monthly_macro_data.csv", index_col=0, parse_dates=True)
    quarterly = pd.read_csv(DATA / "quarterly_credit_data.csv", index_col=0, parse_dates=True)

    # Chart 1: Historical US Equity Drawdowns vs Canadian Asset Transmission (2-panel)
    eps = m["episodes"]
    labels = [e["episode"].replace(" & ", "\n& ").replace(" ", "\n", 1) for e in eps]
    x = np.arange(len(eps))
    w = 0.26

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 3.25), dpi=300)
    sp = [e["sp500_pct"] for e in eps]
    tsx = [e["tsx_pct"] for e in eps]
    xfn = [e["xfn_pct"] for e in eps]

    ax1.bar(x - w, sp, w, label="S&P 500", color=NAVY)
    ax1.bar(x, tsx, w, label="S&P/TSX Composite", color=TEAL)
    ax1.bar(x + w, xfn, w, label="TSX Financials (XFN)", color=GOLD)
    ax1.axhline(0, color="#333", linewidth=0.8)
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=7.5)
    ax1.set_ylabel("Peak-to-Trough Return (%)")
    ax1.set_title("Equity Drawdowns Across 5 US Bear Episodes (2000–2022)", fontweight="bold", color=NAVY)
    ax1.grid(axis="y", linestyle="--", alpha=0.8)
    ax1.legend(frameon=False, fontsize=7.3, loc="lower right")
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    fx = [e["usdcad_pct"] for e in eps]
    exp = [e["exports_to_us_trough_pct"] for e in eps]
    ax2.bar(x - 0.18, fx, 0.34, label="USD/CAD Move (% up = weaker CAD)", color=RED)
    ax2.bar(x + 0.18, exp, 0.34, label="CA Goods Exports to US Trough (%)", color=NAVY)
    ax2.axhline(0, color="#333", linewidth=0.8)
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels, fontsize=7.5)
    ax2.set_ylabel("Percentage Change (%)")
    ax2.set_title("FX Shock (USD/CAD) & Export Contraction to US", fontweight="bold", color=NAVY)
    ax2.grid(axis="y", linestyle="--", alpha=0.8)
    ax2.legend(frameon=False, fontsize=7.3, loc="upper right")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    plt.tight_layout(pad=1.2)
    fig.savefig(CHARTS / "01_historical_drawdowns_transmission.png", dpi=300)
    plt.close(fig)

    # Chart 2: Downside Beta Asymmetry & Cross-Border Export Dependence (2-panel, taller for page 2 balance)
    wk = daily[["sp500", "tsx", "usdcad"]].resample("W-FRI").last().pct_change().dropna() * 100.0
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.85), dpi=300)

    down = wk[wk["sp500"] <= -2.0]
    mid = wk[(wk["sp500"] > -2.0) & (wk["sp500"] < 2.0)]
    up = wk[wk["sp500"] >= 2.0]

    ax1.scatter(mid["sp500"], mid["tsx"], s=9, alpha=0.35, color=SLATE, label="Normal weeks (|SPX| < 2%)")
    ax1.scatter(down["sp500"], down["tsx"], s=14, alpha=0.72, color=RED, label=f"Stress weeks <= -2% (beta={m['betas']['tsx_down_2pct']['beta']:.2f})")
    ax1.scatter(up["sp500"], up["tsx"], s=14, alpha=0.65, color=TEAL, label=f"Up weeks >= +2% (beta={m['betas']['tsx_up_2pct']['beta']:.2f})")

    # Fit lines for down and all
    xs_d = np.linspace(down["sp500"].min(), -2.0, 40)
    p_d = np.polyfit(down["sp500"], down["tsx"], 1)
    ax1.plot(xs_d, np.polyval(p_d, xs_d), color=RED, linewidth=1.8)
    xs_a = np.linspace(wk["sp500"].min(), wk["sp500"].max(), 60)
    p_a = np.polyfit(wk["sp500"], wk["tsx"], 1)
    ax1.plot(xs_a, np.polyval(p_a, xs_a), color=NAVY, linewidth=1.2, linestyle="--", label=f"Full-sample beta={m['betas']['tsx_all']['beta']:.2f} (r={m['betas']['tsx_all']['corr']:.2f})")

    ax1.axhline(0, color="#666", linewidth=0.6)
    ax1.axvline(0, color="#666", linewidth=0.6)
    ax1.set_xlabel("S&P 500 Weekly Return (%)")
    ax1.set_ylabel("S&P/TSX Weekly Return (%)")
    ax1.set_title("Asymmetric Downside Beta: TSX vs. S&P 500 (2001–2026)", fontweight="bold", color=NAVY)
    ax1.grid(True, linestyle="--", alpha=0.7)
    ax1.legend(frameon=False, fontsize=7.1, loc="upper left")
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel 2: Monthly US Goods Imports from Canada ($B) & US Share of Total Canadian Goods Exports (%)
    tr = monthly[["impca_usd_m", "us_share_of_ca_exports_pct"]].dropna().loc["2005-01-01":]
    tr_12m_bn = tr["impca_usd_m"].rolling(12).sum() / 1000.0
    share_12m = tr["us_share_of_ca_exports_pct"].rolling(12).mean()

    l1 = ax2.plot(tr_12m_bn.index, tr_12m_bn.values, color=NAVY, linewidth=1.8, label="CA Goods Exports to US (12m sum, $B, L)")
    ax2.set_ylabel("12-Month Goods Exports to US (USD Billions)", color=NAVY)
    ax2.tick_params(axis="y", labelcolor=NAVY)
    ax2.set_title("Canada's Structural Export Dependence on US Demand", fontweight="bold", color=NAVY)
    ax2.grid(True, linestyle="--", alpha=0.7)
    ax2.spines["top"].set_visible(False)

    ax2b = ax2.twinx()
    l2 = ax2b.plot(share_12m.index, share_12m.values, color=GOLD, linewidth=1.6, linestyle="-", label="US Share of Total CA Goods Exports (%, R)")
    ax2b.set_ylabel("US Share of CA Goods Exports (%)", color=GOLD)
    ax2b.tick_params(axis="y", labelcolor=GOLD)
    ax2b.set_ylim(55, 85)
    ax2b.spines["top"].set_visible(False)

    lines = l1 + l2
    labs = [l.get_label() for l in lines]
    ax2.legend(lines, labs, frameon=False, fontsize=7.0, loc="upper left")

    plt.tight_layout(pad=1.2)
    fig.savefig(CHARTS / "02_downside_beta_and_trade.png", dpi=300)
    plt.close(fig)

    # Chart 3: Canada vs US Household Debt Vulnerability & Hypothetical 2027 Scenario Impacts (2-panel)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 3.65), dpi=300)

    q = quarterly[["ca_hh_debt_gdp", "us_hh_debt_gdp"]].dropna().loc["2000-01-01":]
    ax1.plot(q.index, q["ca_hh_debt_gdp"], color=RED, linewidth=2.0, label=f"Canada Household Debt/GDP ({q['ca_hh_debt_gdp'].iloc[-1]:.1f}%)")
    ax1.plot(q.index, q["us_hh_debt_gdp"], color=NAVY, linewidth=1.8, label=f"US Household Debt/GDP ({q['us_hh_debt_gdp'].iloc[-1]:.1f}%)")
    ax1.fill_between(q.index, q["us_hh_debt_gdp"], q["ca_hh_debt_gdp"], where=q["ca_hh_debt_gdp"] > q["us_hh_debt_gdp"], color=RED, alpha=0.10)
    ax1.set_ylabel("Household Credit (% of GDP, BIS)")
    ax1.set_title("Domestic Amplifier: Household Leverage Gap (+32.6 pp)", fontweight="bold", color=NAVY)
    ax1.grid(True, linestyle="--", alpha=0.7)
    ax1.legend(frameon=False, fontsize=7.4, loc="upper left")
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Panel 2: Hypothetical 2027 Scenario Comparison
    sc_names = ["S1: Multiple\nCompression\n(50%)", "S2: US Earnings\nRecession\n(35%)", "S3: Credit / Tariff\nTail Shock\n(15%)"]
    sp_shocks = [-15, -25, -40]
    tsx_shocks = [-9, -22, -38]
    cad_moves = [2.0, 5.5, 9.5]
    xs = np.arange(3)
    ax2.bar(xs - 0.24, sp_shocks, 0.24, label="S&P 500 Shock (%)", color=NAVY)
    ax2.bar(xs, tsx_shocks, 0.24, label="S&P/TSX Impact (%)", color=TEAL)
    ax2.bar(xs + 0.24, cad_moves, 0.24, label="USD/CAD Rise (% weaker CAD)", color=RED)
    ax2.axhline(0, color="#333", linewidth=0.8)
    for i, (a, b, c) in enumerate(zip(sp_shocks, tsx_shocks, cad_moves)):
        ax2.text(i - 0.24, a - 2.6, f"{a}%", ha="center", fontsize=7.2, color=NAVY, fontweight="bold")
        ax2.text(i, b - 2.6, f"{b}%", ha="center", fontsize=7.2, color=TEAL, fontweight="bold")
        ax2.text(i + 0.24, c + 1.1, f"+{c:.1f}%", ha="center", fontsize=7.2, color=RED, fontweight="bold")
    ax2.set_xticks(xs)
    ax2.set_xticklabels(sc_names, fontsize=7.6)
    ax2.set_ylim(-47, 16)
    ax2.set_ylabel("Hypothetical 12-Month Move (%)")
    ax2.set_title("Illustrative 2027 Downturn Scenarios (Hypothetical)", fontweight="bold", color=NAVY)
    ax2.grid(axis="y", linestyle="--", alpha=0.8)
    ax2.legend(frameon=False, fontsize=7.1, loc="lower left")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    plt.tight_layout(pad=1.2)
    fig.savefig(CHARTS / "03_household_debt_and_scenarios.png", dpi=300)
    plt.close(fig)
    print("Generated 3 charts successfully.")


if __name__ == "__main__":
    main()
