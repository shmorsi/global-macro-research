"""v2 module: robotics, AI capex, power, prosperity, geopolitics, trade anchors.
Reads data/raw + data/manual; appends to outputs/results.json; writes figures 9-13."""
import json
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parents[1]
RAW, MAN, OUT, FIG = ROOT / "data/raw", ROOT / "data/manual", ROOT / "outputs", ROOT / "figures"
NAVY, RED, GREY, GOLD, TEAL = "#0B2545", "#C0392B", "#8D99AE", "#D4A017", "#13828C"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.alpha": .25, "figure.dpi": 200, "savefig.bbox": "tight"})
R = json.loads((OUT / "results.json").read_text())
def fred(s): return pd.read_csv(RAW / f"fred_{s}.csv", index_col=0, parse_dates=True).iloc[:, 0].dropna()
def src(ax, t, y=-0.15): ax.text(0, y, "Source: " + t, transform=ax.transAxes, fontsize=6.3, color="#555")
V = {}

# --- robots: density, installations, ageing (T6)
ifr = pd.read_csv(MAN / "ifr_2026.csv"); glob_ = pd.read_csv(MAN / "ifr_2026_global.csv").set_index("item").value
ifr["age65_2025"] = [fred(f"SPPOP65UPTOZS{c}").iloc[-1] for c in ifr.iso3]
rho, p = stats.spearmanr(ifr.robot_density_2025, ifr.age65_2025)
pr, pp = stats.pearsonr(ifr.robot_density_2025, ifr.age65_2025)
V["T6"] = {"n": len(ifr), "spearman_rho": round(rho, 2), "p": round(p, 3), "pearson_r": round(pr, 2), "pearson_p": round(pp, 3), "pass": bool(rho > 0)}
V["ifr"] = ifr[["country", "robot_density_2025", "installations_2025", "age65_2025"]].round(1).to_dict(orient="records")
V["ifr_global"] = {k: float(v) for k, v in glob_.items()}
V["us_vs_canada_density_gap_pct"] = round(100 * (323 / 242 - 1), 1)
V["china_installs_vs_us_x"] = round(354226 / 38428, 1)
fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.7))
d = ifr.sort_values("robot_density_2025")
cols = [RED if c == "CHN" else (TEAL if c == "CAN" else (NAVY if c == "USA" else GREY)) for c in d.iso3]
axes[0].barh(d.country, d.robot_density_2025, color=cols); axes[0].axvline(152, color=GOLD, ls="--", lw=1, label="World avg 152"); axes[0].legend(frameon=False, fontsize=6.5, loc="lower right"); axes[0].set_xlim(0, 1250); axes[1].set_xlim(0, 430)
for i, v in enumerate(d.robot_density_2025): axes[0].text(v + 10, i, f"{v:.0f}", va="center", fontsize=6.5)
axes[0].set_title("Robot density 2025, robots per 10k mfg workers", fontsize=8.3)
ins = ifr.dropna(subset=["installations_2025"]).sort_values("installations_2025")
axes[1].barh(ins.country, ins.installations_2025 / 1000, color=[RED if c == "CHN" else (NAVY if c == "USA" else GREY) for c in ins.iso3])
for i, v in enumerate(ins.installations_2025 / 1000): axes[1].text(v + 4, i, f"{v:.1f}k", va="center", fontsize=6.5)
axes[1].set_title("Industrial robot installations 2025, thousands", fontsize=8.3)
src(axes[0], "IFR World Robotics 2026 (press conf. p.14) and IFR density release 12 Nov 2026.", y=-0.17)
fig.savefig(FIG / "fig9_robots.png"); plt.close(fig)
fig, ax = plt.subplots(figsize=(3.6, 2.6))
ax.scatter(ifr.age65_2025, ifr.robot_density_2025, color=NAVY)
for _, r_ in ifr.iterrows(): ax.annotate(r_.iso3, (r_.age65_2025, r_.robot_density_2025), xytext=(3, 3), textcoords="offset points", fontsize=7)
ax.set_xlabel("Population 65+, % of total (2025)"); ax.set_ylabel("Robot density 2025")
ax.set_title(f"Ageing vs automation: Spearman rho = {rho:.2f} (n = {len(ifr)})", fontsize=8)
src(ax, "IFR (density); World Bank via FRED (SPPOP65UPTOZS*).", y=-0.27)
fig.savefig(FIG / "fig11_ageing.png"); plt.close(fig)

# --- AI capex contribution to GDP (T7)
ipe, sw = fred("Y034RY2Q224SBEA"), fred("B985RY2Q224SBEA")
tech = (ipe + sw).dropna(); t4 = tech.rolling(4).mean()
gdp = fred("GDPC1"); gdp_g = 100 * ((gdp / gdp.shift(1)) ** 4 - 1)
last4, base = tech.iloc[-4:].mean(), tech["2015":"2019"].mean()
gdp_last4 = gdp_g.iloc[-4:].mean()
V["T7"] = {"tech_contrib_last4q_pp": round(last4, 2), "tech_contrib_2015_2019_pp": round(base, 2), "gdp_growth_last4q": round(gdp_last4, 2),
           "share_of_gdp_growth_last4q_pct": round(100 * last4 / gdp_last4, 0), "last_quarter": str(tech.index[-1].date()),
           "ipe_last4q": round(ipe.iloc[-4:].mean(), 2), "software_last4q": round(sw.iloc[-4:].mean(), 2), "pass": bool(last4 > base)}
ipei = fred("MPU4910163"); ipei.index = ipei.index.year
V["ipe_intensity_contrib_lp"] = {str(y): round(float(ipei[y]), 2) for y in ipei.index if y >= 2019}
fig, ax = plt.subplots(figsize=(3.6, 2.6))
ax.bar(tech["2015":].index, tech["2015":], width=70, color=GREY, label="Quarterly")
ax.plot(t4["2015":], color=NAVY, lw=1.6, label="4-qtr avg"); ax.axhline(base, color=GOLD, ls="--", lw=1, label=f"2015-19 mean {base:.2f}")
ax.set_title("IT equipment + software: contribution to\nUS real GDP growth, pp (annualised)", fontsize=8); ax.legend(frameon=False, fontsize=6.5)
src(ax, "BEA via FRED (Y034RY2Q224SBEA + B985RY2Q224SBEA).", y=-0.2)
fig.savefig(FIG / "fig10_capex.png"); plt.close(fig)

# --- power (T9), labour share (T8), prosperity (T10)
el, cpi = fred("CUSR0000SEHF01"), fred("CPIAUCSL")
el_y, cpi_y = 100 * (el / el.shift(12) - 1), 100 * (cpi / cpi.shift(12) - 1)
V["T9"] = {"electricity_cpi_yoy": round(el_y.iloc[-1], 2), "cpi_yoy": round(cpi_y.iloc[-1], 2), "month": str(el.index[-1].date()),
           "electricity_cpi_yoy_avg_2015_2019": round(el_y["2015":"2019"].mean(), 2), "pass": bool(el_y.iloc[-1] > cpi_y.iloc[-1])}
ipp = fred("IPG2211S"); V["electric_power_ip_yoy"] = round(100 * (ipp.iloc[-1] / ipp.iloc[-13] - 1), 2)
ls = fred("PRS85006173")
V["T8"] = {"labour_share_2019Q4": round(ls["2019-10-01"], 1), "labour_share_latest": round(ls.iloc[-1], 1), "latest": str(ls.index[-1].date()),
           "change": round(ls.iloc[-1] - ls["2019-10-01"], 1), "pass": bool(ls.iloc[-1] < ls["2019-10-01"])}
wk = fred("LES1252881600Q"); V["real_median_weekly_earnings_growth_2019Q4_latest_pa"] = round(100 * np.log(wk.iloc[-1] / wk["2019-10-01"]) / ((wk.index[-1] - pd.Timestamp("2019-10-01")).days / 365.25), 2)
gu, gc = fred("NYGDPPCAPKDUSA"), fred("NYGDPPCAPKDCAN"); gu.index, gc.index = gu.index.year, gc.index.year
gu_g, gc_g = 100 * np.log(gu[2025] / gu[2019]) / 6, 100 * np.log(gc[2025] / gc[2019]) / 6
V["T10"] = {"us_gdppc_growth_2019_2025": round(gu_g, 2), "ca_gdppc_growth_2019_2025": round(gc_g, 2),
            "ca_as_pct_of_us_2019": round(100 * gc[2019] / gu[2019], 1), "ca_as_pct_of_us_2025": round(100 * gc[2025] / gu[2025], 1), "pass": bool(gu_g > gc_g)}
q = pd.read_csv(RAW / "36100206.csv", low_memory=False); q = q[q["Labour productivity measures and related measures"] == "Labour share"]
cls_ = pd.Series(q.VALUE.values, index=pd.to_datetime(q.REF_DATE.astype(str))).dropna()
V["ca_labour_share_index"] = {"2019Q4": round(cls_["2019-10-01"], 1), "latest": round(cls_.iloc[-1], 1), "latest_date": str(cls_.index[-1].date())}
fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.5))
axes[0].plot(100 * gu.loc[2010:] / gu[2019], color=NAVY, lw=1.6, label="US"); axes[0].plot(100 * gc.loc[2010:] / gc[2019], color=RED, lw=1.6, label="Canada")
axes[0].axhline(100, color="k", lw=.5); axes[0].set_title("Real GDP per capita, 2019 = 100", fontsize=8.3); axes[0].legend(frameon=False, fontsize=7)
axes[1].plot(el_y["2019":], color=GOLD, lw=1.5, label="Electricity CPI y/y"); axes[1].plot(cpi_y["2019":], color=NAVY, lw=1.2, label="All-items CPI y/y")
axes[1].set_title("US electricity vs headline inflation, %", fontsize=8.3); axes[1].legend(frameon=False, fontsize=7)
import matplotlib.dates as mdates
axes[1].xaxis.set_major_locator(mdates.YearLocator(2)); axes[1].xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
src(axes[0], "World Bank via FRED (NYGDPPCAPKD); BLS via FRED (CUSR0000SEHF01, CPIAUCSL).", y=-0.17)
fig.savefig(FIG / "fig12_prosperity_power.png"); plt.close(fig)

# --- geopolitics: China share of US imports, reshoring construction
ich, itot = fred("IMPCH"), fred("IMP0004")
sh = 100 * ich.rolling(12).sum() / itot.rolling(12).sum()
V["china_share_us_imports_12m"] = {"peak": round(sh.max(), 1), "peak_date": str(sh.idxmax().date()), "latest": round(sh.iloc[-1], 1), "latest_date": str(sh.index[-1].date()),
                                   "2017": round(sh["2017-12-01"], 1)}
mc = fred("TLMFGCONS")
V["mfg_construction"] = {"latest_saar_bn": round(mc.iloc[-1] / 1000, 1), "latest": str(mc.index[-1].date()), "avg_2015_2019_bn": round(mc["2015":"2019"].mean() / 1000, 1),
                         "ratio_vs_2015_2019": round(mc.iloc[-1] / mc["2015":"2019"].mean(), 2), "peak_bn": round(mc.max() / 1000, 1), "peak_date": str(mc.idxmax().date())}
me = fred("MANEMP"); V["mfg_employment_k"] = {"2019-12": round(me["2019-12-01"]), "latest": round(me.iloc[-1]), "latest_date": str(me.index[-1].date())}
fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.5))
axes[0].plot(sh["2005":], color=RED, lw=1.6); axes[0].set_title("China's share of US goods imports, %, 12m", fontsize=8.3)
axes[1].plot(mc["2010":] / 1000, color=NAVY, lw=1.6); axes[1].set_title("US manufacturing construction, $bn SAAR", fontsize=8.3)
for a_ in axes: a_.xaxis.set_major_locator(mdates.YearLocator(4)); a_.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
src(axes[0], "Census via FRED (IMPCH, IMP0004, TLMFGCONS).", y=-0.17)
fig.savefig(FIG / "fig13_geopolitics.png"); plt.close(fig)

# --- trade anchors (levels used for targets/invalidation)
d10, d2 = fred("DGS10"), fred("DGS2"); slope = 100 * (d10 - d2).dropna()
boc = pd.read_csv(RAW / "boc_valet.csv", parse_dates=["date"]).set_index("date").apply(pd.to_numeric, errors="coerce")
sp = 100 * (d10 - boc["BD.CDN.10YR.DQ.YLD"]).dropna()
cad = fred("EXCAUS")
V["anchors"] = {"us_2s10s_now": round(slope.iloc[-1]), "us_2s10s_median_1990_2019": round(slope["1990":"2019"].median()),
                "us_2s10s_median_since_2000": round(slope["2000":].median()),
                "spread_now": R["markets"]["ust_minus_goc_10y_bp"], "spread_max_since_2000": round(sp["2000":].max()), "spread_max_date": str(sp["2000":].idxmax().date()),
                "spread_median_since_2000": round(sp["2000":].median()), "usdcad_now_monthly": round(cad.iloc[-1], 3), "usdcad_avg_2015_2019": round(cad["2015":"2019"].mean(), 3),
                "us10_now": round(d10.iloc[-1], 2), "us10_date": str(d10.index[-1].date())}
R["v2"] = V
(OUT / "results.json").write_text(json.dumps(R, indent=2, default=str))
print(json.dumps(V, indent=1, default=str))
