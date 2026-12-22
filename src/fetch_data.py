"""Download every raw input used in the note. Requires env var FRED_API_KEY (never printed)."""
import io, json, os, zipfile, time
from pathlib import Path
import pandas as pd
import requests

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (research script)"}

FRED = {
    # BLS productivity (annual, private nonfarm business; index 2017=100)
    "MPU4910062": "PNFB labour productivity index",
    "MFPNFBS": "PNFB total factor productivity index",
    "MPU4910152": "PNFB contribution of capital intensity (index)",
    "MPU4910182": "PNFB contribution of labour composition (index)",
    # quarterly
    "OPHNFB": "Nonfarm business output per hour",
    "GDPC1": "US real GDP",
    "GDPPOT": "CBO real potential GDP",
    "PCEPILFE": "Core PCE price index",
    # monthly
    "GS10": "10-yr Treasury CMT", "GS2": "2-yr Treasury CMT",
    "DGS10": "10-yr Treasury CMT, daily", "DGS2": "2-yr Treasury CMT, daily",
    "DFII10": "10-yr TIPS real yield", "THREEFYTP10": "Kim-Wright 10-yr term premium",
    "FEDFUNDS": "Effective fed funds", "EXCAUS": "CAD per USD",
    "IRLTLT01CAM156N": "Canada long-term government bond yield (OECD)",
    # v2: robotics, AI capex, prosperity, geopolitics
    "Y034RY2Q224SBEA": "Contribution to real GDP growth: information processing equipment",
    "B985RY2Q224SBEA": "Contribution to real GDP growth: software",
    "MPU4910163": "PNFB contribution of IPE intensity to labour productivity",
    "PRS85006173": "Nonfarm business labour share", "CUSR0000SEHF01": "CPI electricity",
    "LES1252881600Q": "Real median weekly earnings", "A939RX0Q048SBEA": "US real GDP per capita",
    "NYGDPPCAPKDUSA": "US GDP per capita, constant USD (World Bank)", "NYGDPPCAPKDCAN": "Canada GDP per capita, constant USD (World Bank)",
    "IMPCH": "US imports from China", "IMP0004": "US imports, total (customs)", "TLMFGCONS": "Construction spending: manufacturing",
    "IPG2211S": "IP: electric power", "MANEMP": "Manufacturing employment",
    "SPPOP65UPTOZSUSA": "Population 65+ share, USA",
    "SPPOP65UPTOZSCAN": "Population 65+ share, CAN",
    "SPPOP65UPTOZSCHN": "Population 65+ share, CHN",
    "SPPOP65UPTOZSJPN": "Population 65+ share, JPN",
    "SPPOP65UPTOZSKOR": "Population 65+ share, KOR",
    "SPPOP65UPTOZSDEU": "Population 65+ share, DEU",
    "SPPOP65UPTOZSSGP": "Population 65+ share, SGP",
    "SPPOP65UPTOZSMEX": "Population 65+ share, MEX",
    "CPIAUCSL": "US CPI", "FEDTARMDLR": "FOMC SEP longer-run funds rate, median",
}

def fred(sid):
    key = os.environ["FRED_API_KEY"]
    r = requests.get("https://api.stlouisfed.org/fred/series/observations",
                     params={"series_id": sid, "api_key": key, "file_type": "json"}, timeout=60)
    r.raise_for_status()
    obs = r.json()["observations"]
    s = pd.Series({o["date"]: o["value"] for o in obs}, name=sid)
    s = pd.to_numeric(s.replace(".", None), errors="coerce")
    s.index = pd.to_datetime(s.index)
    return s

def main():
    meta = {}
    for sid, desc in FRED.items():
        s = fred(sid); s.to_csv(RAW / f"fred_{sid}.csv", header=True)
        meta[sid] = {"desc": desc, "first": str(s.dropna().index.min().date()),
                     "last": str(s.dropna().index.max().date()), "n": int(s.notna().sum())}
        time.sleep(0.3)
    ny = "https://www.newyorkfed.org/medialibrary/media/research/economists/williams/data/"
    for f in ["Holston_Laubach_Williams_current_estimates.xlsx", "Laubach_Williams_current_estimates.xlsx"]:
        (RAW / f).write_bytes(requests.get(ny + f, headers=UA, timeout=60).content)
    for t in ["36100206", "36100208"]:
        z = requests.get(f"https://www150.statcan.gc.ca/n1/tbl/csv/{t}-eng.zip", headers=UA, timeout=120).content
        zipfile.ZipFile(io.BytesIO(z)).extract(f"{t}.csv", RAW)
    v = requests.get("https://www.bankofcanada.ca/valet/observations/"
                     "BD.CDN.10YR.DQ.YLD,BD.CDN.2YR.DQ.YLD,V39079/json?start_date=2000-01-01", timeout=60).json()
    rows = [{"date": o["d"], **{k: (o[k]["v"] if k in o else None) for k in
            ["BD.CDN.10YR.DQ.YLD", "BD.CDN.2YR.DQ.YLD", "V39079"]}} for o in v["observations"]]
    pd.DataFrame(rows).to_csv(RAW / "boc_valet.csv", index=False)
    v = requests.get("https://www.bankofcanada.ca/valet/observations/"
                     "STATIC_INFLATIONCALC,CPI_TRIM,CPI_MEDIAN/json?start_date=2000-01-01", timeout=60).json()
    rows = [{"date": o["d"], **{k: (o[k]["v"] if k in o else None) for k in
            ["STATIC_INFLATIONCALC", "CPI_TRIM", "CPI_MEDIAN"]}} for o in v["observations"]]
    pd.DataFrame(rows).sort_values("date").to_csv(RAW / "boc_valet_cpi.csv", index=False)
    meta["_pulled"] = time.strftime("%Y-%m-%d %H:%M %Z")
    (RAW / "manifest.json").write_text(json.dumps(meta, indent=2))
    print(json.dumps(meta, indent=1))

if __name__ == "__main__":
    main()
