"""Empirical Big Debt Cycles Analytics (Dalio Framework) & Credit-Cycle Percentile Engine."""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "outputs"
OUT.mkdir(parents=True, exist_ok=True)


def run_analysis() -> dict:
    qdf = pd.read_csv(DATA / "debt_cycles_quarterly.csv", parse_dates=["date"]).set_index("date")
    cdf = pd.read_csv(DATA / "credit_spreads_daily.csv", parse_dates=["date"]).set_index("date")
    prov = json.loads((DATA / "provenance.json").read_text())

    def last_valid(col: str) -> tuple[str, float]:
        s = qdf[col].dropna()
        return str(s.index[-1].date()), round(float(s.iloc[-1]), 2)

    fed_dt, fed_val = last_valid("us_fed_debt_gdp")
    us_priv_dt, us_priv_val = last_valid("us_priv_credit_gdp")
    ca_priv_dt, ca_priv_val = last_valid("ca_priv_credit_gdp")
    tdsp_dt, tdsp_val = last_valid("us_hh_debt_service")
    gr_dt, gr_val = last_valid("g_minus_r")
    y10_dt, y10_val = last_valid("us_10y")
    ngdp_dt, ngdp_val = last_valid("us_nom_gdp_yoy")

    # Historical regime comparison (Dalio Big Debt Cycles eras)
    eras = [
        ("1970–1981 Inflationary Debt Erosion", "1970-01-01", "1981-12-31"),
        ("1982–2007 Secular Private Credit Expansion", "1982-01-01", "2007-12-31"),
        ("2008–2019 GFC Beautiful Deleveraging (Private)", "2008-01-01", "2019-12-31"),
        ("2020–2023 Pandemic Fiscal Surge & Inflation Shock", "2020-01-01", "2023-12-31"),
        ("2024–2026 Late-Cycle Fiscal Dominance", "2024-01-01", "2026-12-31"),
    ]
    era_table = []
    for label, s_dt, e_dt in eras:
        sub = qdf.loc[s_dt:e_dt]
        era_table.append({
            "era": label,
            "avg_fed_debt_gdp": round(float(sub["us_fed_debt_gdp"].mean()), 1) if sub["us_fed_debt_gdp"].notna().any() else None,
            "avg_us_priv_gdp": round(float(sub["us_priv_credit_gdp"].mean()), 1) if sub["us_priv_credit_gdp"].notna().any() else None,
            "avg_ca_priv_gdp": round(float(sub["ca_priv_credit_gdp"].mean()), 1) if sub["ca_priv_credit_gdp"].notna().any() else None,
            "avg_nom_gdp_yoy": round(float(sub["us_nom_gdp_yoy"].mean()), 2) if sub["us_nom_gdp_yoy"].notna().any() else None,
            "avg_us_10y": round(float(sub["us_10y"].mean()), 2) if sub["us_10y"].notna().any() else None,
            "avg_g_minus_r": round(float(sub["g_minus_r"].mean()), 2) if sub["g_minus_r"].notna().any() else None,
        })

    # 73-Year Moody's Baa - 10Y Treasury Credit Cycle (1953-2026) + 3-Year ICE BofA HY/IG OAS
    baa_sp = qdf["baa_10y_spread_bps"].dropna()
    baa_latest = float(baa_sp.iloc[-1])
    baa_pct = float((baa_sp <= baa_latest).mean() * 100.0)
    hy = cdf["us_hy_oas"].dropna()
    ig = cdf["us_ig_oas"].dropna()
    hy_latest = float(hy.iloc[-1])
    ig_latest = float(ig.iloc[-1])
    hy_pct = float((hy <= hy_latest).mean() * 100.0)
    ig_pct = float((ig <= ig_latest).mean() * 100.0)

    metrics = {
        "provenance": prov,
        "latest": {
            "us_fed_debt_gdp": {"date": fed_dt, "value": fed_val},
            "us_priv_credit_gdp": {"date": us_priv_dt, "value": us_priv_val},
            "ca_priv_credit_gdp": {"date": ca_priv_dt, "value": ca_priv_val},
            "ca_minus_us_priv_gap_pp": round(ca_priv_val - us_priv_val, 1),
            "us_hh_debt_service": {"date": tdsp_dt, "value": tdsp_val},
            "us_nom_gdp_yoy": {"date": ngdp_dt, "value": ngdp_val},
            "us_10y": {"date": y10_dt, "value": y10_val},
            "g_minus_r": {"date": gr_dt, "value": gr_val},
        },
        "credit_73y_baa": {
            "start": str(baa_sp.index.min().date()),
            "end": str(baa_sp.index.max().date()),
            "quarters": int(len(baa_sp)),
            "latest_bps": round(baa_latest, 0),
            "median_bps": round(float(baa_sp.median()), 0),
            "p90_bps": round(float(baa_sp.quantile(0.90)), 0),
            "percentile": round(baa_pct, 1),
        },
        "credit_3y_ice": {
            "hy_start": str(hy.index.min().date()),
            "hy_end": str(hy.index.max().date()),
            "hy_obs": int(len(hy)),
            "hy_latest_bps": round(hy_latest * 100, 0),
            "hy_median_bps": round(float(hy.median()) * 100, 0),
            "hy_p90_bps": round(float(hy.quantile(0.90)) * 100, 0),
            "hy_percentile": round(hy_pct, 1),
            "ig_latest_bps": round(ig_latest * 100, 0),
            "ig_median_bps": round(float(ig.median()) * 100, 0),
            "ig_percentile": round(ig_pct, 1),
        },
        "eras": era_table,
    }
    (OUT / "debt_cycle_metrics.json").write_text(json.dumps(metrics, indent=2))
    print(f"Debt cycle analysis complete: US Fed Debt/GDP={fed_val}%, CA Priv={ca_priv_val}% vs US Priv={us_priv_val}%, g-r={gr_val}pp, HY OAS={hy_latest*100:.0f}bps ({hy_pct:.1f}th pct)")
    return metrics


if __name__ == "__main__":
    run_analysis()
