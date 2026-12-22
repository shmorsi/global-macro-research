"""Live data pipeline and empirical analysis:
How Would a Downturn in the US Stock Market Affect Canada?

Sources:
- Yahoo Finance (v8 chart API): ^GSPC (S&P 500), ^GSPTSE (S&P/TSX Composite),
  XFN.TO (S&P/TSX Capped Financials), XEG.TO (S&P/TSX Capped Energy),
  RY.TO, TD.TO, BNS.TO, BMO.TO, CM.TO, NA.TO (Big-6 Canadian banks)
- FRED API: DEXCAUS (USD/CAD), DCOILWTICO (WTI Crude), DGS10 (US 10Y), DGS2 (US 2Y),
  FEDFUNDS (Fed Funds), IMPCA (US goods imports from Canada, USD millions),
  XTEXVA01CAM667S (Canada total goods exports, USD), QCAHAM770A (BIS Canada household debt % GDP),
  QUSHAM770A (BIS US household debt % GDP), QCAPAM770A (BIS Canada private non-financial credit % GDP),
  QUSPAM770A (BIS US private non-financial credit % GDP), LRUNTTTTCAM156S (Canada unemployment),
  UNRATE (US unemployment), VIXCLS (VIX), BAMLH0A0HYM2 (US HY OAS), IRLTLT01CAM156N (Canada 10Y yield)
- Bank of Canada Valet API: V39079 (BoC Target Overnight Rate),
  BD.CDN.10YR.DQ.YLD (GoC 10Y daily yield), BD.CDN.2YR.DQ.YLD (GoC 2Y daily yield)
"""
from __future__ import annotations

import datetime as dt
import json
import math
import os
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
OUT_DIR = ROOT / "outputs"
DATA_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=True)

FRED_KEY = os.environ["FRED_API_KEY"]
HEADERS = {"User-Agent": "Mozilla/5.0"}


def get_json(url: str) -> dict:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode())


def fetch_fred(series_id: str, start: str = "1999-01-01") -> pd.Series:
    url = (
        f"https://api.stlouisfed.org/fred/series/observations"
        f"?series_id={series_id}&api_key={FRED_KEY}&file_type=json"
        f"&observation_start={start}"
    )
    d = get_json(url)
    rows = []
    for o in d.get("observations", []):
        if o["value"] != ".":
            rows.append((pd.Timestamp(o["date"]), float(o["value"])))
    s = pd.Series({k: v for k, v in rows}, name=series_id).sort_index()
    return s


def fetch_boc(series_id: str, start: str = "1999-01-01") -> pd.Series:
    url = f"https://www.bankofcanada.ca/valet/observations/{series_id}/json?start_date={start}"
    d = get_json(url)
    rows = []
    for o in d.get("observations", []):
        val = o.get(series_id, {}).get("v")
        if val not in (None, ""):
            rows.append((pd.Timestamp(o["d"]), float(val)))
    return pd.Series({k: v for k, v in rows}, name=series_id).sort_index()


def fetch_yahoo(symbol: str, start: str = "1999-01-01") -> pd.Series:
    p1 = int(pd.Timestamp(start).timestamp())
    p2 = int(pd.Timestamp.now('UTC').timestamp())
    url = (
        f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(symbol)}"
        f"?period1={p1}&period2={p2}&interval=1d&includeAdjustedClose=true"
    )
    d = get_json(url)
    res = d["chart"]["result"][0]
    ts = res["timestamp"]
    adj = res["indicators"].get("adjclose", [{}])[0].get("adjclose")
    close = res["indicators"]["quote"][0]["close"]
    vals = adj if adj and any(x is not None for x in adj) else close
    rows = []
    for t, v in zip(ts, vals):
        if v is not None and not math.isnan(v):
            rows.append((pd.Timestamp(dt.datetime.fromtimestamp(t, dt.timezone.utc).date()), float(v)))
    s = pd.Series({k: v for k, v in rows}, name=symbol).sort_index()
    s = s[~s.index.duplicated(keep="last")]
    return s


def pct_change_between(s: pd.Series, start: str, end: str) -> float | None:
    sub = s.loc[start:end].dropna()
    if len(sub) < 2:
        return None
    return float((sub.iloc[-1] / sub.iloc[0] - 1.0) * 100.0)


def diff_between(s: pd.Series, start: str, end: str) -> float | None:
    sub = s.loc[start:end].dropna()
    if len(sub) < 2:
        return None
    return float(sub.iloc[-1] - sub.iloc[0])


def val_near(s: pd.Series, date_str: str, window_days: int = 15) -> float | None:
    t = pd.Timestamp(date_str)
    sub = s.loc[t - pd.Timedelta(days=window_days): t + pd.Timedelta(days=window_days)].dropna()
    if sub.empty:
        return None
    idx = (sub.index - t).abs().argmin()
    return float(sub.iloc[idx])


def main() -> None:
    print("Fetching Yahoo Finance equity indices & Canadian sector ETFs...")
    sp500 = fetch_yahoo("^GSPC")
    tsx = fetch_yahoo("^GSPTSE")
    xfn = fetch_yahoo("XFN.TO")
    xeg = fetch_yahoo("XEG.TO")

    print("Fetching FRED macro, FX, oil, trade, and BIS credit series...")
    usdcad = fetch_fred("DEXCAUS")
    wti = fetch_fred("DCOILWTICO")
    us10y = fetch_fred("DGS10")
    us2y = fetch_fred("DGS2")
    fedfunds = fetch_fred("FEDFUNDS")
    impca = fetch_fred("IMPCA")                  # US goods imports from Canada ($M, monthly)
    ca_tot_exp = fetch_fred("XTEXVA01CAM667S")   # Canada total goods exports (USD, monthly)
    ca_hh_debt = fetch_fred("QCAHAM770A")        # Canada household debt % GDP
    us_hh_debt = fetch_fred("QUSHAM770A")        # US household debt % GDP
    ca_priv_cred = fetch_fred("QCAPAM770A")      # Canada private non-fin credit % GDP
    us_priv_cred = fetch_fred("QUSPAM770A")      # US private non-fin credit % GDP
    ca_unemp = fetch_fred("LRUNTTTTCAM156S")     # Canada unemployment %
    us_unemp = fetch_fred("UNRATE")              # US unemployment %
    vix = fetch_fred("VIXCLS")
    hy_oas = fetch_fred("BAMLH0A0HYM2")
    ca10y_m = fetch_fred("IRLTLT01CAM156N")
    boc_m = fetch_fred("IRSTCB01CAM156N")

    print("Fetching Bank of Canada Valet rates...")
    boc_rate = fetch_boc("V39079")
    goc10y = fetch_boc("BD.CDN.10YR.DQ.YLD")
    goc2y = fetch_boc("BD.CDN.2YR.DQ.YLD")

    # Save raw aligned daily and monthly CSVs for reproducibility
    daily = pd.DataFrame({
        "sp500": sp500,
        "tsx": tsx,
        "xfn": xfn,
        "xeg": xeg,
        "usdcad": usdcad,
        "wti": wti,
        "us10y": us10y,
        "us2y": us2y,
        "goc10y": goc10y,
        "goc2y": goc2y,
        "boc_rate": boc_rate,
        "vix": vix,
        "hy_oas": hy_oas,
    }).sort_index()
    daily.to_csv(DATA_DIR / "daily_market_data.csv")

    monthly = pd.DataFrame({
        "impca_usd_m": impca,
        "ca_total_exports_usd_m": ca_tot_exp / 1e6,
        "ca_unemp": ca_unemp,
        "us_unemp": us_unemp,
        "fedfunds": fedfunds,
        "ca10y_m": ca10y_m,
    }).sort_index()
    monthly["us_share_of_ca_exports_pct"] = (monthly["impca_usd_m"] / monthly["ca_total_exports_usd_m"]) * 100.0
    monthly.to_csv(DATA_DIR / "monthly_macro_data.csv")

    quarterly = pd.DataFrame({
        "ca_hh_debt_gdp": ca_hh_debt,
        "us_hh_debt_gdp": us_hh_debt,
        "ca_priv_cred_gdp": ca_priv_cred,
        "us_priv_cred_gdp": us_priv_cred,
    }).sort_index()
    quarterly.to_csv(DATA_DIR / "quarterly_credit_data.csv")

    # 1. Historical US equity drawdown episodes (S&P 500 peak-to-trough)
    episodes_def = [
        ("2000–02 Dot-Com", "2000-03-24", "2002-10-09"),
        ("2008–09 GFC", "2007-10-09", "2009-03-09"),
        ("2015–16 Oil & Growth", "2015-05-21", "2016-02-11"),
        ("2020 COVID Shock", "2020-02-19", "2020-03-23"),
        ("2022 Rate Shock", "2022-01-03", "2022-10-12"),
    ]

    episodes = []
    for name, start, end in episodes_def:
        sp_ret = pct_change_between(sp500, start, end)
        tsx_ret = pct_change_between(tsx, start, end)
        xfn_ret = pct_change_between(xfn, start, end)
        xeg_ret = pct_change_between(xeg, start, end)
        fx_ret = pct_change_between(usdcad, start, end)   # + means USD/CAD up (CAD weaker)
        wti_ret = pct_change_between(wti, start, end)
        # BoC policy rate change over episode + 6m lag for delayed cuts
        end_6m = (pd.Timestamp(end) + pd.DateOffset(months=6)).strftime("%Y-%m-%d")
        boc_full = boc_rate.combine_first(boc_m.resample("D").ffill())
        boc_chg_ep = diff_between(boc_full, start, end)
        boc_chg_6m = diff_between(boc_full, start, end_6m)
        goc10_chg = diff_between(goc10y, start, end)
        if goc10_chg is None:
            goc10_chg = diff_between(ca10y_m, start, end)
        us10_chg = diff_between(us10y, start, end)
        # Export impact: YoY or peak-to-trough in IMPCA around episode (+6m)
        imp_sub = impca.loc[start:end_6m].dropna()
        imp_peak_to_trough = None
        if len(imp_sub) >= 2:
            imp_peak_to_trough = float((imp_sub.min() / imp_sub.iloc[0] - 1.0) * 100.0)
        # Canada unemployment change (start to end + 6m)
        u_sub = ca_unemp.loc[start:end_6m].dropna()
        unemp_chg = float(u_sub.max() - u_sub.iloc[0]) if len(u_sub) >= 2 else None

        episodes.append({
            "episode": name,
            "start": start,
            "end": end,
            "sp500_pct": round(sp_ret, 1) if sp_ret is not None else None,
            "tsx_pct": round(tsx_ret, 1) if tsx_ret is not None else None,
            "tsx_beta_ratio": round(tsx_ret / sp_ret, 2) if (tsx_ret is not None and sp_ret) else None,
            "xfn_pct": round(xfn_ret, 1) if xfn_ret is not None else None,
            "xeg_pct": round(xeg_ret, 1) if xeg_ret is not None else None,
            "usdcad_pct": round(fx_ret, 1) if fx_ret is not None else None,
            "wti_pct": round(wti_ret, 1) if wti_ret is not None else None,
            "goc10y_bp": round(goc10_chg * 100) if goc10_chg is not None else None,
            "us10y_bp": round(us10_chg * 100) if us10_chg is not None else None,
            "boc_ep_bp": round(boc_chg_ep * 100) if boc_chg_ep is not None else None,
            "boc_6m_bp": round(boc_chg_6m * 100) if boc_chg_6m is not None else None,
            "exports_to_us_trough_pct": round(imp_peak_to_trough, 1) if imp_peak_to_trough is not None else None,
            "ca_unemp_rise_pp": round(unemp_chg, 1) if unemp_chg is not None else None,
        })

    # 2. Weekly return regression / downside-beta analysis (2001-2026)
    wk = daily[["sp500", "tsx", "xfn", "xeg", "usdcad", "wti"]].resample("W-FRI").last().pct_change().dropna() * 100.0
    wk_rates = daily[["goc10y", "us10y", "goc2y", "us2y"]].resample("W-FRI").last().diff().dropna() * 100.0  # bp

    def ols_beta(x: pd.Series, y: pd.Series) -> dict:
        df = pd.concat([x, y], axis=1).dropna()
        xv, yv = df.iloc[:, 0].values, df.iloc[:, 1].values
        cov = np.cov(xv, yv, ddof=1)
        beta = cov[0, 1] / cov[0, 0]
        corr = np.corrcoef(xv, yv)[0, 1]
        return {"beta": round(float(beta), 3), "corr": round(float(corr), 3), "n": int(len(df))}

    down_weeks = wk[wk["sp500"] <= -2.0]
    up_weeks = wk[wk["sp500"] >= 2.0]

    betas = {
        "tsx_all": ols_beta(wk["sp500"], wk["tsx"]),
        "tsx_down_2pct": ols_beta(down_weeks["sp500"], down_weeks["tsx"]),
        "tsx_up_2pct": ols_beta(up_weeks["sp500"], up_weeks["tsx"]),
        "xfn_all": ols_beta(wk["sp500"], wk["xfn"]),
        "xeg_all": ols_beta(wk["sp500"], wk["xeg"]),
        "usdcad_all": ols_beta(wk["sp500"], wk["usdcad"]),
        "wti_all": ols_beta(wk["sp500"], wk["wti"]),
        "goc10_vs_us10_wk_bp": ols_beta(wk_rates["us10y"], wk_rates["goc10y"]),
        "goc2_vs_us2_wk_bp": ols_beta(wk_rates["us2y"], wk_rates["goc2y"]),
    }

    # Mean weekly response on S&P 500 <= -2% weeks vs >= +2% weeks
    stress_means = {
        "n_down_weeks": int(len(down_weeks)),
        "mean_sp500_down": round(float(down_weeks["sp500"].mean()), 2),
        "mean_tsx_down": round(float(down_weeks["tsx"].mean()), 2),
        "mean_xfn_down": round(float(down_weeks["xfn"].mean()), 2),
        "mean_xeg_down": round(float(down_weeks["xeg"].mean()), 2),
        "mean_usdcad_down": round(float(down_weeks["usdcad"].mean()), 2),
        "mean_wti_down": round(float(down_weeks["wti"].mean()), 2),
        "n_up_weeks": int(len(up_weeks)),
        "mean_sp500_up": round(float(up_weeks["sp500"].mean()), 2),
        "mean_tsx_up": round(float(up_weeks["tsx"].mean()), 2),
        "mean_usdcad_up": round(float(up_weeks["usdcad"].mean()), 2),
    }

    # Latest baseline snapshot (Dec 2026)
    latest_imp = impca.dropna()
    latest_tot = ca_tot_exp.dropna() / 1e6
    common_trade = pd.concat([latest_imp.rename("us"), latest_tot.rename("tot")], axis=1).dropna()
    last_12m_us_exp_bn = float(common_trade["us"].tail(12).sum() / 1000.0)
    last_12m_tot_exp_bn = float(common_trade["tot"].tail(12).sum() / 1000.0)
    us_export_share_12m = float(last_12m_us_exp_bn / last_12m_tot_exp_bn * 100.0)

    baseline = {
        "as_of_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "sp500": {"value": round(float(sp500.iloc[-1]), 2), "date": str(sp500.index[-1].date())},
        "tsx": {"value": round(float(tsx.iloc[-1]), 2), "date": str(tsx.index[-1].date())},
        "usdcad": {"value": round(float(usdcad.iloc[-1]), 4), "date": str(usdcad.index[-1].date())},
        "wti": {"value": round(float(wti.iloc[-1]), 2), "date": str(wti.index[-1].date())},
        "us10y": {"value": round(float(us10y.iloc[-1]), 2), "date": str(us10y.index[-1].date())},
        "us2y": {"value": round(float(us2y.iloc[-1]), 2), "date": str(us2y.index[-1].date())},
        "goc10y": {"value": round(float(goc10y.iloc[-1]), 2), "date": str(goc10y.index[-1].date())},
        "goc2y": {"value": round(float(goc2y.iloc[-1]), 2), "date": str(goc2y.index[-1].date())},
        "boc_rate": {"value": round(float(boc_rate.iloc[-1]), 2), "date": str(boc_rate.index[-1].date())},
        "fedfunds": {"value": round(float(fedfunds.iloc[-1]), 2), "date": str(fedfunds.index[-1].date())},
        "goc_us_10y_spread_bp": round(float((goc10y.iloc[-1] - us10y.iloc[-1]) * 100)),
        "goc_us_2y_spread_bp": round(float((goc2y.iloc[-1] - us2y.iloc[-1]) * 100)),
        "ca_hh_debt_gdp": {"value": round(float(ca_hh_debt.iloc[-1]), 1), "date": str(ca_hh_debt.index[-1].date())},
        "us_hh_debt_gdp": {"value": round(float(us_hh_debt.iloc[-1]), 1), "date": str(us_hh_debt.index[-1].date())},
        "ca_priv_cred_gdp": {"value": round(float(ca_priv_cred.iloc[-1]), 1), "date": str(ca_priv_cred.index[-1].date())},
        "us_priv_cred_gdp": {"value": round(float(us_priv_cred.iloc[-1]), 1), "date": str(us_priv_cred.index[-1].date())},
        "ca_unemp": {"value": round(float(ca_unemp.iloc[-1]), 1), "date": str(ca_unemp.index[-1].date())},
        "us_unemp": {"value": round(float(us_unemp.iloc[-1]), 1), "date": str(us_unemp.index[-1].date())},
        "vix": {"value": round(float(vix.iloc[-1]), 2), "date": str(vix.index[-1].date())},
        "hy_oas": {"value": round(float(hy_oas.iloc[-1]), 2), "date": str(hy_oas.index[-1].date())},
        "us_exports_12m_usd_bn": round(last_12m_us_exp_bn, 1),
        "tot_exports_12m_usd_bn": round(last_12m_tot_exp_bn, 1),
        "us_export_share_12m_pct": round(us_export_share_12m, 1),
        "trade_latest_date": str(common_trade.index[-1].date()),
    }

    # 3. Explicitly Hypothetical 12-Month Scenario Matrix (2027)
    # Anchored to empirical betas and historical drawdown episodes
    scenarios = [
        {
            "name": "Scenario 1: Tech / Multiple-Compression Correction (No US Recession)",
            "prob_pct": 50,
            "sp500_shock": "-15%",
            "tsx_impact": "-9%",
            "usdcad_target": "1.47 (+2%)",
            "wti_target": "$70 (-10%)",
            "goc10y_bp": "-45 bp",
            "boc_action": "-25 to -50 bp",
            "canada_outcome": "TSX outperforms S&P 500 (echoing 2022); financials resilient; mild CAD softening.",
        },
        {
            "name": "Scenario 2: Cyclical US Earnings Recession (Base Downturn Risk)",
            "prob_pct": 35,
            "sp500_shock": "-25%",
            "tsx_impact": "-22%",
            "usdcad_target": "1.52 (+5.5%)",
            "wti_target": "$58 (-25%)",
            "goc10y_bp": "-95 bp",
            "boc_action": "-100 to -125 bp",
            "canada_outcome": "Exports to US contract 10-15%; Big-6 PCLs rise; GoC 10Y rallies sharply; USD/CAD breaks 1.50.",
        },
        {
            "name": "Scenario 3: Credit / Tariff-Amplified Tail Shock (GFC-Style Stress)",
            "prob_pct": 15,
            "sp500_shock": "-40%",
            "tsx_impact": "-38%",
            "usdcad_target": "1.58 (+9.5%)",
            "wti_target": "$45 (-42%)",
            "goc10y_bp": "-140 bp",
            "boc_action": "-175 to -200 bp",
            "canada_outcome": "TSX downside beta converges toward 1.0; energy & banks sell off; household debt (99.6% GDP) amplifies domestic drag.",
        },
    ]

    metrics = {
        "baseline": baseline,
        "episodes": episodes,
        "betas": betas,
        "stress_means": stress_means,
        "scenarios": scenarios,
    }
    (OUT_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2))
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
