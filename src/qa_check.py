"""Independent QA: (1) recompute key numbers straight from raw files, without analysis.py;
(2) confirm each number appears in the PDF text; (3) confirm quoted literature figures appear
in the source documents (if a local copy of the literature folder is given as argv[1])."""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]; RAW = ROOT / "data/raw"
pdf = subprocess.run(["pdftotext", "-layout", str(ROOT / "note/AI_Robotics_Productivity_Neutral_Rate.pdf"), "-"], capture_output=True, text=True).stdout
flat = re.sub(r"\s+", " ", pdf)
res = []
def chk(label, ok, detail=""): res.append((label, bool(ok), detail))
def fr(s): return pd.read_csv(RAW / f"fred_{s}.csv", index_col=0, parse_dates=True).iloc[:, 0].dropna()

# 1. independent recomputation
op = fr("OPHNFB"); n = (2026 + 6/12) - (2019 + 9/12)
us = 100 * np.log(op["2026-07-01"] / op["2019-10-01"]) / n
q = pd.read_csv(RAW / "36100206.csv", low_memory=False); q = q[q["Labour productivity measures and related measures"] == "Labour productivity"]
cq = pd.Series(q.VALUE.values, index=pd.to_datetime(q.REF_DATE.astype(str)))
ca = 100 * np.log(cq["2026-07-01"] / cq["2019-10-01"]) / n
d10 = fr("DGS10"); boc = pd.read_csv(RAW / "boc_valet.csv").dropna(subset=["BD.CDN.10YR.DQ.YLD"])
spread = round(100 * (d10.iloc[-1] - boc["BD.CDN.10YR.DQ.YLD"].iloc[-1]))
tfp = fr("MFPNFBS"); tfp.index = tfp.index.year
t0419 = 100 * np.log(tfp[2019] / tfp[2004]) / 15; t1925 = 100 * np.log(tfp[2025] / tfp[2019]) / 6
h = pd.read_excel(RAW / "Holston_Laubach_Williams_current_estimates.xlsx", sheet_name="HLW Estimates", header=None, skiprows=6)
h = h[pd.to_datetime(h[0], errors="coerce").notna()]; last = h.iloc[-1]
for label, val, s in [("US LP 2019Q4-2026Q3", us, "2.25%"), ("Canada LP 2019Q4-2026Q3", ca, "0.39%"),
                      ("US TFP 2004-19", t0419, "0.59%"), ("US TFP 2019-25", t1925, "1.09%"),
                      ("HLW US r* 2026Q3", last[10], "1.09%"), ("HLW CA r* 2026Q3", last[11], "1.81%"),
                      ("UST 10y", d10.iloc[-1], "4.86%"), ("UST-GoC spread bp", spread, "130 bp")]:
    exp = float(re.sub(r"[^0-9.]", "", s.split()[0]))
    chk(f"recompute {label} = {val:.2f} vs note {s}", abs(round(val, 2) - exp) < 0.006 or (s.endswith("bp") and val == exp))
    chk(f"in PDF: '{s}' ({label})", s.replace(" bp", "") in flat)
# 2. results.json values in the PDF
r = json.loads((ROOT / "outputs/results.json").read_text())
for s in ["116.4", "102.7", "1.54%", "3.07%", "1.49%", "-0.84", "0.16", "+1.44", "-2.69", "1.53 pp", "67%", "+0.71", "1.86 pp",
          "2.59%", "2.63%", "0.85%", "3.26%", "3.88%", "3.4%", "2.50%", "2.75%", "99th", "1.419",
          "2.50 (-0.50)", "3.00 (0.00)", "3.90 (+0.90)", "1.35 / 2.60", "1.60 / 2.85", "2.05 / 3.30", "3.35", "3.85", "4.75",
          "14 bp", "130 bp", "158 bp", "23 bp", "117 bp", "60 bp", "80 bp"]:
    chk(f"in PDF: '{s}'", s in flat)
# 2b. v2 independent recomputation (robotics, capex, power, prosperity, geopolitics)
from scipy.stats import spearmanr
tech = (fr("Y034RY2Q224SBEA") + fr("B985RY2Q224SBEA")).dropna()
gdp = fr("GDPC1"); gg = 100 * ((gdp / gdp.shift(1)) ** 4 - 1)
el, cpi = fr("CUSR0000SEHF01"), fr("CPIAUCSL"); ely, cpy = 100 * (el / el.shift(12) - 1), 100 * (cpi / cpi.shift(12) - 1)
ls_ = fr("PRS85006173"); gu, gc = fr("NYGDPPCAPKDUSA"), fr("NYGDPPCAPKDCAN"); gu.index, gc.index = gu.index.year, gc.index.year
sh = 100 * fr("IMPCH").rolling(12).sum() / fr("IMP0004").rolling(12).sum(); mc = fr("TLMFGCONS")
ifr = pd.read_csv(ROOT / "data/manual/ifr_2026.csv"); age = {c: fr(f"SPPOP65UPTOZS{c}").iloc[-1] for c in ifr.iso3}
rho = spearmanr([age[c] for c in ifr.iso3], ifr.robot_density_2025)[0]
for label, val, s in [("tech capex contrib last 4q", tech.iloc[-4:].mean(), "1.02 pp"), ("tech capex contrib 2015-19", tech["2015":"2019"].mean(), "0.30 pp"),
                      ("electricity CPI y/y", ely.iloc[-1], "3.74%"), ("all-items CPI y/y", cpy.iloc[-1], "3.73%"),
                      ("electricity CPI avg 2015-19", ely["2015":"2019"].mean(), "0.52%"),
                      ("labour share 2019Q4", ls_["2019-10-01"], "99.6"), ("labour share latest", ls_.iloc[-1], "93.3"),
                      ("US GDPpc growth 2019-25", 100 * np.log(gu[2025] / gu[2019]) / 6, "1.78%"), ("CA GDPpc growth 2019-25", 100 * np.log(gc[2025] / gc[2019]) / 6, "0.12%"),
                      ("CA/US GDPpc 2019", 100 * gc[2019] / gu[2019], "73.9%"), ("CA/US GDPpc 2025", 100 * gc[2025] / gu[2025], "66.8%"),
                      ("China share US imports peak", sh.max(), "21.8%"), ("China share US imports latest", sh.iloc[-1], "7.8%"),
                      ("mfg construction latest $bn", mc.iloc[-1] / 1000, "168.6bn"), ("mfg construction x 2015-19", mc.iloc[-1] / mc["2015":"2019"].mean(), "2.18x"),
                      ("Spearman ageing vs density", rho, "0.48")]:
    exp = float(re.sub(r"[^0-9.]", "", s.split()[0])); d = 1 if s in ("99.6", "93.3", "73.9%", "66.8%", "21.8%", "7.8%", "168.6bn") else 2
    chk(f"recompute {label} = {val:.{d}f} vs note {s}", abs(round(val, d) - exp) < 10 ** -d * 0.6)
    chk(f"in PDF: '{s}' ({label})", s.replace(" pp", "").replace("bn", "") in flat)
for s in ["603,307", "354,226", "38,428", "5,079,078", "655,000", "806,000", "59%", "55%", "147%", "7,000", "174", "323", "242", "193", "$730bn", "$208.8bn",
          "C$399mm", "C$111.8bn", "C$0.76", "13.3%", "9 of 10", "9/10"]:
    chk(f"in PDF (v2): '{s}'", s in flat)
# 3. literature quotes
lit = Path(sys.argv[1]) if len(sys.argv) > 1 else None
if lit and lit.exists():
    def page_has(fname, page, needle):
        t = subprocess.run(["pdftotext", "-f", str(page), "-l", str(page), str(lit / fname), "-"], capture_output=True, text=True).stdout
        return needle in re.sub(r"\s+", " ", t)
    for f_, p, s in [("acemoglu2024.pdf", 5, "no more than 0.71% in total"), ("acemoglu2024.pdf", 5, "0.07% increase in TFP growth annually"),
                     ("acemoglu2024.pdf", 1, "less than 0.55%"), ("acemoglu2024.pdf", 5, "around 1.1% over the next 10 years"),
                     ("oecd_miracle.pdf", 4, "0.25-0.6 percentage points"), ("oecd_miracle.pdf", 11, "capital multiplier of 1.5"),
                     ("oecd_miracle.pdf", 11, "1-1.5 percentage points"), ("gs2023.pdf", 1, "just under 1½pp"),
                     ("gs2023.pdf", 13, "around 1.5pp/year in the 10 years"), ("gs2023.pdf", 14, "0.3-3.0"), ("gs2023.pdf", 15, "7% or almost"),
                     ("bry_arxiv.pdf", 1, "by 15% on average"), ("bry_arxiv.pdf", 1, "5,172"), ("bry_arxiv.pdf", 3, "increase of 30%"),
                     ("hlw2023.pdf", 43, "fixed at unity"), ("hlw2023.pdf", 54, "1.097")]:
        chk(f"lit {f_} PDF p.{p}: '{s}'", page_has(f_, p, s))
    for f_, p, s in [("ifr_exec_2026.pdf", 4, "603,307"), ("ifr_exec_2026.pdf", 4, "5,079,078"), ("ifr_exec_2026.pdf", 4, "354,226"),
                     ("ifr_exec_2026.pdf", 4, "655,000"), ("ifr_exec_2026.pdf", 4, "806,000"), ("ifr_exec_2026.pdf", 5, "38,428 units; +12%"),
                     ("ifr_press_2026.pdf", 14, "59% in China"), ("ifr_press_2026.pdf", 15, "Share of Chinese suppliers at 55%"),
                     ("ifr_press_2026.pdf", 17, "Reshoring policy drives robot demand"), ("ifr_press_2026.pdf", 32, "7,000"), ("ifr_press_2026.pdf", 33, "174")]:
        chk(f"lit {f_} PDF p.{p}: '{s}'", page_has(f_, p, s))
    for f_, s in [("ifr_density_2026.txt", "1,066 industrial units"), ("ifr_density_2026.txt", "323 units"), ("ifr_density_2026.txt", "Canada follows with 242 units"),
                  ("ifr_density_2026.txt", "193 units"), ("ifr_density_2026.txt", "increased by 147 %"), ("ifr_density_2026.txt", "risen to 152 units"),
                  ("boc_sap2026_21.txt", "2.50% to 3.50%"), ("boc_sap2026_21.txt", "2.25% to 3.25%"),
                  ("boc_sap2026_21.txt", "supported by investment in artificial intelligence (AI) and its broader adoption"),
                  ("boc_sap2026_20.txt", "around 0.4 pps over the next 10 years in the United States"),
                  ("boc_sap2026_20.txt", "invest heavily in AI capacity in 2026")]:
        chk(f"lit {f_}: '{s[:50]}'", s in re.sub(r"\s+", " ", (lit / f_).read_text()))
fails = [x for x in res if not x[1]]
lines = [f"{'PASS' if ok else 'FAIL'} | {lab}" for lab, ok, _ in res]
(ROOT / "outputs/qa_results.txt").write_text("\n".join(lines) + f"\n\n{len(res)-len(fails)}/{len(res)} checks passed\n")
print("\n".join(lines)); print(f"{len(res)-len(fails)}/{len(res)} passed")
