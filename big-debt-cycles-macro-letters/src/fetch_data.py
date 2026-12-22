"""Fetch 75-year US & Canadian debt-cycle, nominal growth, rates, and 30-year credit-spread history from FRED/BIS."""
from __future__ import annotations

import json
import os
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DATA.mkdir(parents=True, exist_ok=True)

SERIES = {
    "us_fed_debt_gdp": "GFDEGDQ188S",
    "us_hh_debt_service": "TDSP",
    "us_priv_credit_gdp": "QUSPAM770A",
    "ca_priv_credit_gdp": "QCAPAM770A",
    "us_nom_gdp": "GDP",
    "us_10y": "GS10",
    "fed_funds": "FEDFUNDS",
    "us_2s10s": "T10Y2Y",
    "us_hy_oas": "BAMLH0A0HYM2",
    "us_ig_oas": "BAMLC0A0CM",
    "us_baa_yield": "BAA",
}


def fetch_fred(series_id: str, api_key: str) -> pd.Series:
    url = (
        f"https://api.stlouisfed.org/fred/series/observations?"
        f"series_id={series_id}&api_key={api_key}&file_type=json&observation_start=1950-01-01"
    )
    req = urllib.request.Request(url, headers={"User-Agent": "SherifMorsiResearch/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        payload = json.loads(r.read().decode("utf-8"))
    dates, vals = [], []
    for o in payload.get("observations", []):
        if o.get("value") not in (None, "."):
            dates.append(pd.to_datetime(o["date"]))
            vals.append(float(o["value"]))
    return pd.Series(vals, index=pd.DatetimeIndex(dates), name=series_id)


def main() -> None:
    api_key = os.environ["FRED_API_KEY"]
    prov = {"fetch_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "series": {}}
    q_frames = {}
    daily_credit = {}

    for name, sid in SERIES.items():
        s = fetch_fred(sid, api_key)
        prov["series"][name] = {
            "fred_id": sid,
            "start": str(s.index.min().date()),
            "end": str(s.index.max().date()),
            "count": int(len(s)),
            "latest": round(float(s.iloc[-1]), 3),
        }
        if name in ("us_hy_oas", "us_ig_oas"):
            daily_credit[name] = s
        q_frames[name] = s.resample("QE").last()

    qdf = pd.DataFrame(q_frames)
    qdf["us_nom_gdp_yoy"] = qdf["us_nom_gdp"].pct_change(4) * 100.0
    qdf["g_minus_r"] = qdf["us_nom_gdp_yoy"] - qdf["us_10y"]
    qdf["baa_10y_spread_bps"] = (qdf["us_baa_yield"] - qdf["us_10y"]) * 100.0
    qdf.index.name = "date"
    qdf.to_csv(DATA / "debt_cycles_quarterly.csv")

    cdf = pd.DataFrame(daily_credit)
    cdf.index.name = "date"
    cdf.to_csv(DATA / "credit_spreads_daily.csv")

    (DATA / "provenance.json").write_text(json.dumps(prov, indent=2))
    print(f"Fetched {len(SERIES)} FRED/BIS series. Quarterly rows={len(qdf)}, Daily credit rows={len(cdf)}.")


if __name__ == "__main__":
    main()
