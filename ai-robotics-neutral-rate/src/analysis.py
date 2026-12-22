"""All computations behind the note. Reads data/raw, writes outputs/ and figures/."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RAW, OUT, FIG = ROOT / "data/raw", ROOT / "outputs", ROOT / "figures"
OUT.mkdir(exist_ok=True); FIG.mkdir(exist_ok=True)
NAVY, RED, GREY, GOLD, TEAL = "#0B2545", "#C0392B", "#8D99AE", "#D4A017", "#13828C"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.grid": True, "grid.alpha": .25,
                     "figure.dpi": 200, "savefig.bbox": "tight"})
R = {}  # results

def fred(sid):
    s = pd.read_csv(RAW / f"fred_{sid}.csv", index_col=0, parse_dates=True).iloc[:, 0]
    return s.dropna()

def ann_growth(s, a, b):
    """Annualised log growth (%) of an annual index between years a and b."""
    s = s.copy(); s.index = s.index.year
    return 100 * np.log(s[b] / s[a]) / (b - a)

def src(fig_or_ax, text, y=-0.2):
    fig_or_ax.text(0, y, "Source: " + text, transform=fig_or_ax.transAxes, fontsize=6.5, color="#555")

# ---------------------------------------------------------------- 1. US growth accounting (BLS)
lp, tfp = fred("MPU4910062"), fred("MFPNFBS")
ki, lc = fred("MPU4910152"), fred("MPU4910182")
periods = [(1987, 1995), (1995, 2004), (2004, 2019), (2019, int(lp.index.year.max()))]
rows = []
for a, b in periods:
    rows.append({"country": "US", "period": f"{a}-{b}", "labour_productivity": ann_growth(lp, a, b),
                 "capital_intensity": ann_growth(ki, a, b), "labour_composition": ann_growth(lc, a, b),
                 "tfp": ann_growth(tfp, a, b)})
# ---------------------------------------------------------------- 2. Canada growth accounting (StatCan 36-10-0208)
sc = pd.read_csv(RAW / "36100208.csv", low_memory=False)
sc = sc[sc["North American Industry Classification System (NAICS)"] == "Business sector"]
def scs(var):
    x = sc[sc["Multifactor productivity and related variables"] == var][["REF_DATE", "VALUE"]]
    return pd.Series(x.VALUE.values, index=pd.to_datetime(x.REF_DATE.astype(str))).dropna()
c_lp, c_mfp = scs("Labour productivity"), scs("Multifactor productivity")
c_ki = scs("Contribution of capital intensity to labour productivity growth")
c_lc = scs("Contribution of labour composition to labour productivity growth")
c_ict, c_nict = scs("Capital input of information and communications technologies"), scs("Capital input of non-information and communications technologies")
cend = int(c_lp.index.year.max())
for a, b in [(1987, 1995), (1995, 2004), (2004, 2019), (2019, cend)]:
    rows.append({"country": "Canada", "period": f"{a}-{b}", "labour_productivity": ann_growth(c_lp, a, b),
                 "capital_intensity": ann_growth(c_ki, a, b), "labour_composition": ann_growth(c_lc, a, b),
                 "tfp": ann_growth(c_mfp, a, b)})
ga = pd.DataFrame(rows)
ga["residual_check"] = ga.labour_productivity - ga.capital_intensity - ga.labour_composition - ga.tfp
ga.round(3).to_csv(OUT / "growth_accounting.csv", index=False)
R["growth_accounting"] = ga.round(2).to_dict(orient="records")
R["us_last_year"], R["ca_last_year"] = int(lp.index.year.max()), cend
R["ca_ict_capital_growth_1995_2004"] = round(ann_growth(c_ict, 1995, 2004), 2)
R["ca_ict_capital_growth_2004_2019"] = round(ann_growth(c_ict, 2004, 2019), 2)

# T1
u = ga[ga.country == "US"].set_index("period")
acc = u.loc["1995-2004", "labour_productivity"] - u.loc["1987-1995", "labour_productivity"]
acc_tfp = u.loc["1995-2004", "tfp"] - u.loc["1987-1995", "tfp"]
R["T1"] = {"lp_acceleration_pp": round(acc, 2), "tfp_acceleration_pp": round(acc_tfp, 2),
           "tfp_share_of_acceleration": round(acc_tfp / acc, 2), "pass": bool(acc > 1.0 and acc_tfp / acc > 0.5)}

# Fig 1: stacked decomposition
fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.9), sharey=True)
for ax, ctry in zip(axes, ["US", "Canada"]):
    d = ga[ga.country == ctry]; x = np.arange(len(d))
    bottom_pos = np.zeros(len(d)); bottom_neg = np.zeros(len(d))
    for col, colr, lab in [("capital_intensity", NAVY, "Capital deepening"), ("labour_composition", GREY, "Labour composition"), ("tfp", GOLD, "TFP / MFP")]:
        v = d[col].values; b = np.where(v >= 0, bottom_pos, bottom_neg)
        ax.bar(x, v, bottom=b, color=colr, width=.6, label=lab)
        bottom_pos += np.where(v >= 0, v, 0); bottom_neg += np.where(v < 0, v, 0)
    ax.plot(x, d.labour_productivity, "D", color=RED, ms=5, label="Labour productivity")
    for xi, v in zip(x, d.labour_productivity): ax.annotate(f"{v:.1f}", (xi, v), xytext=(7, 0), textcoords="offset points", fontsize=7, color=RED, va="center")
    ax.set_xticks(x, d.period, fontsize=7.5); ax.set_title({"US": "US private nonfarm business (BLS)", "Canada": "Canada business sector (StatCan)"}[ctry], fontsize=9)
    ax.axhline(0, color="k", lw=.6)
axes[0].set_ylabel("% per year (log, annualised)")
axes[0].legend(fontsize=6.5, loc="upper right", frameon=False)
src(axes[0], y=-0.16, text="BLS via FRED (MPU4910062, MFPNFBS, MPU4910152, MPU4910182); StatCan table 36-10-0208-01. Author's calculations.")
fig.savefig(FIG / "fig1_growth_accounting.png"); plt.close(fig)

# ---------------------------------------------------------------- 3. Quarterly LP, US vs Canada (T2, T3)
op = fred("OPHNFB")
q = pd.read_csv(RAW / "36100206.csv", low_memory=False)
q = q[q["Labour productivity measures and related measures"] == "Labour productivity"]
cq = pd.Series(q.VALUE.values, index=pd.to_datetime(q.REF_DATE.astype(str))).dropna()
def qgrowth(s, a, b):
    a, b = pd.Timestamp(a), pd.Timestamp(b); n = (b.year - a.year) + (b.month - a.month) / 12
    return 100 * np.log(s[b] / s[a]) / n
last_q = min(op.index.max(), cq.index.max())
R["latest_quarter_common"] = str(last_q.date())
R["us_lp_last_obs"], R["ca_lp_last_obs"] = str(op.index.max().date()), str(cq.index.max().date())
us_post = qgrowth(op, "2019-10-01", op.index.max()); us_pre = qgrowth(op, "2004-10-01", "2019-10-01")
ca_post = qgrowth(cq, "2019-10-01", last_q); us_post_common = qgrowth(op, "2019-10-01", last_q)
R["T2"] = {"us_lp_2019Q4_latest": round(us_post, 2), "us_lp_2004Q4_2019Q4": round(us_pre, 2),
           "difference_pp": round(us_post - us_pre, 2), "pass": bool(us_post - us_pre >= 0.5)}
R["T3"] = {"ca_lp_2019Q4_latest": round(ca_post, 2), "us_lp_same_window": round(us_post_common, 2),
           "gap_pp": round(ca_post - us_post_common, 2), "pass": bool(ca_post < us_post_common)}
R["ca_lp_2004Q4_2019Q4"] = round(qgrowth(cq, "2004-10-01", "2019-10-01"), 2)
# 1995-2004 boom on quarterly data, for the analogy
R["us_lp_1995Q4_2004Q4"] = round(qgrowth(op, "1995-10-01", "2004-10-01"), 2)
R["us_lp_1973Q4_1995Q4"] = round(qgrowth(op, "1973-10-01", "1995-10-01"), 2)
R["us_lp_yoy_latest"] = round(100 * (op.iloc[-1] / op.iloc[-5] - 1), 2)
R["ca_lp_yoy_latest"] = round(100 * (cq.iloc[-1] / cq.iloc[-5] - 1), 2)
# level gap index
base = pd.Timestamp("2019-10-01")
fig, ax = plt.subplots(figsize=(7.2, 2.8))
ui = 100 * op / op[base]; ci = 100 * cq / cq[base]
ax.plot(ui["2015":], color=NAVY, lw=1.6, label="US nonfarm business output per hour")
ax.plot(ci["2015":], color=RED, lw=1.6, label="Canada business-sector labour productivity")
ax.axhline(100, color="k", lw=.5); ax.set_ylabel("Index, 2019Q4 = 100")
ax.annotate(f"US {ui.iloc[-1]:.1f}", (ui.index[-1], ui.iloc[-1]), xytext=(4, 0), textcoords="offset points", color=NAVY, fontsize=7.5)
ax.annotate(f"Canada {ci.iloc[-1]:.1f}", (ci.index[-1], ci.iloc[-1]), xytext=(4, -6), textcoords="offset points", color=RED, fontsize=7.5)
ax.legend(frameon=False, fontsize=7, loc="upper left")
src(ax, "BLS via FRED (OPHNFB); Statistics Canada table 36-10-0206-01. Author's calculations.")
fig.savefig(FIG / "fig2_lp_us_canada.png"); plt.close(fig)
R["us_lp_index_latest"], R["ca_lp_index_latest"] = round(ui.iloc[-1], 1), round(ci[last_q], 1)

# ---------------------------------------------------------------- 4. Long-run TFP and the ICT analogy
t = tfp.copy(); t.index = t.index.year
roll = 100 * np.log(t / t.shift(10)) / 10
fig, ax = plt.subplots(figsize=(7.2, 2.6))
ax.axvspan(1995, 2004, color=GOLD, alpha=.2, label="ICT boom 1995-2004")
ax.axvspan(2023, t.index.max(), color=TEAL, alpha=.15, label="Generative-AI era")
ax.plot(roll, color=NAVY, lw=1.6, label="US PNFB TFP, trailing 10-yr growth")
ax.set_ylabel("% per year"); ax.legend(frameon=False, fontsize=7, loc="upper right")
src(ax, "BLS via FRED (MFPNFBS), annual 1948-%d. Author's calculations." % t.index.max())
fig.savefig(FIG / "fig3_tfp_long.png"); plt.close(fig)
R["tfp_10y_latest"] = round(roll.iloc[-1], 2)
R["tfp_growth_1948_1973"] = round(ann_growth(tfp, 1948, 1973), 2)
R["tfp_growth_1973_1995"] = round(ann_growth(tfp, 1973, 1995), 2)
R["tfp_growth_1995_2004"] = round(ann_growth(tfp, 1995, 2004), 2)
R["tfp_growth_2004_2019"] = round(ann_growth(tfp, 2004, 2019), 2)
R["tfp_growth_2019_last"] = round(ann_growth(tfp, 2019, int(t.index.max())), 2)

# ---------------------------------------------------------------- 5. HLW r* (T5) and LW expectations
h = pd.read_excel(RAW / "Holston_Laubach_Williams_current_estimates.xlsx", sheet_name="HLW Estimates", header=None, skiprows=6)
h = h.iloc[:, [0, 2, 3, 6, 7, 10, 11]]; h.columns = ["date", "g_us", "g_ca", "z_us", "z_ca", "r_us", "r_ca"]
h = h[pd.to_datetime(h.date, errors="coerce").notna()].copy(); h.index = pd.to_datetime(h.date); h = h.drop(columns="date").astype(float)
R["hlw_latest"] = {"date": str(h.index[-1].date()), **{k: round(v, 2) for k, v in h.iloc[-1].items()}}
d0, d1 = pd.Timestamp("1995-10-01"), pd.Timestamp("2004-10-01")
R["T5"] = {"r_us_1995Q4": round(h.r_us[d0], 2), "r_us_2004Q4": round(h.r_us[d1], 2),
           "g_us_1995Q4": round(h.g_us[d0], 2), "g_us_2004Q4": round(h.g_us[d1], 2),
           "d_r": round(h.r_us[d1] - h.r_us[d0], 2), "d_g": round(h.g_us[d1] - h.g_us[d0], 2)}
R["T5"]["pass"] = bool(R["T5"]["d_r"] > 0 and R["T5"]["d_g"] > 0)
R["hlw_r_us_2019Q4"], R["hlw_r_ca_2019Q4"] = round(h.r_us["2019-10-01"], 2), round(h.r_ca["2019-10-01"], 2)
R["hlw_corr_dr_us_ca_since1990"] = round(h.r_us.diff(4)["1990":].corr(h.r_ca.diff(4)["1990":]), 2)
fig, ax = plt.subplots(figsize=(7.2, 2.7))
ax.plot(h.r_us, color=NAVY, lw=1.5, label="US r* (HLW)"); ax.plot(h.r_ca, color=RED, lw=1.5, label="Canada r* (HLW)")
ax.plot(h.g_us, color=NAVY, lw=.8, ls="--", label="US trend growth g"); ax.plot(h.g_ca, color=RED, lw=.8, ls="--", label="Canada trend growth g")
ax.axvspan(pd.Timestamp("1995-01-01"), pd.Timestamp("2004-12-31"), color=GOLD, alpha=.2)
ax.set_ylabel("% (real, one-sided)"); ax.legend(frameon=False, fontsize=7, ncol=2); ax.set_xlim(pd.Timestamp("1975-01-01"), h.index[-1])
src(ax, "Holston, Laubach & Williams (2023), NY Fed current estimates workbook (final data point 2026Q3).")
fig.savefig(FIG / "fig4_hlw.png"); plt.close(fig)

# ---------------------------------------------------------------- 6. T4: productivity -> real 10y
lwi = pd.read_excel(RAW / "Laubach_Williams_current_estimates.xlsx", sheet_name="input data")
lwi.index = pd.to_datetime(lwi.Date); pie = lwi["inflation.expectations"].dropna()
gs10q = fred("GS10").resample("QS").mean()
real10 = (gs10q - pie).dropna()
lpg = 100 * np.log(op / op.shift(40)) / 10
df = pd.concat([real10.rename("real10"), lpg.rename("lpg")], axis=1, sort=True).dropna()["1971":"2026-07-01"]
def nw(d):
    m = sm.OLS(d.real10, sm.add_constant(d.lpg)).fit(cov_type="HAC", cov_kwds={"maxlags": 8})
    return {"slope": round(m.params.lpg, 2), "se": round(m.bse.lpg, 2), "p": round(m.pvalues.lpg, 4), "r2": round(m.rsquared, 2), "n": int(m.nobs),
            "start": str(d.index[0].date()), "end": str(d.index[-1].date())}
R["T4"] = {"full": nw(df), "1971_1999": nw(df[:"1999"]), "2000_2026": nw(df["2000":])}
R["T4"]["pass"] = bool(R["T4"]["full"]["slope"] > 0 and R["T4"]["full"]["p"] < 0.05)
# first-difference robustness (20-quarter changes, non-overlapping)
dd = df.diff(20).iloc[::20].dropna()
m = sm.OLS(dd.real10, sm.add_constant(dd.lpg)).fit()
R["T4"]["robust_5y_changes"] = {"slope": round(m.params.lpg, 2), "p": round(m.pvalues.lpg, 3), "n": int(m.nobs)}
fig, ax = plt.subplots(figsize=(7.2, 2.6))
ax.plot(df.real10, color=NAVY, lw=1.3, label="US real 10-yr yield (GS10 minus LW inflation expectations)")
ax2 = ax.twinx(); ax2.plot(df.lpg, color=GOLD, lw=1.6, label="Trailing 10-yr labour productivity growth (rhs)"); ax2.grid(False)
ax.set_ylabel("%"); ax2.set_ylabel("% per year")
h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels(); ax.legend(h1 + h2, l1 + l2, frameon=False, fontsize=7, loc="upper right")
src(ax, "FRED (GS10, OPHNFB); NY Fed Laubach-Williams input data. Author's calculations.")
fig.savefig(FIG / "fig5_real_rate_vs_lp.png"); plt.close(fig)

# ---------------------------------------------------------------- 7. Markets snapshot
dgs10, dgs2 = fred("DGS10"), fred("DGS2")
boc = pd.read_csv(RAW / "boc_valet.csv", parse_dates=["date"]).set_index("date").apply(pd.to_numeric, errors="coerce")
c10, c2, onr = boc["BD.CDN.10YR.DQ.YLD"].dropna(), boc["BD.CDN.2YR.DQ.YLD"].dropna(), boc["V39079"].dropna()
tp, tips = fred("THREEFYTP10"), fred("DFII10"); cad = fred("EXCAUS"); ff = fred("FEDFUNDS"); lr = fred("FEDTARMDLR")
mk = {"us10": (dgs10.iloc[-1], dgs10.index[-1]), "us2": (dgs2.iloc[-1], dgs2.index[-1]), "ca10": (c10.iloc[-1], c10.index[-1]),
      "ca2": (c2.iloc[-1], c2.index[-1]), "boc_target": (onr.iloc[-1], onr.index[-1]), "kw_tp10": (tp.iloc[-1], tp.index[-1]),
      "tips10": (tips.iloc[-1], tips.index[-1]), "usdcad_monthly": (cad.iloc[-1], cad.index[-1]), "effr_monthly": (ff.iloc[-1], ff.index[-1]),
      "fomc_longrun_median": (lr.iloc[-1], lr.index[-1])}
R["markets"] = {k: {"value": round(float(v), 3), "date": str(d.date())} for k, (v, d) in mk.items()}
R["markets"]["us_2s10s_bp"] = round(100 * (dgs10.iloc[-1] - dgs2.iloc[-1]))
R["markets"]["ca_2s10s_bp"] = round(100 * (c10.iloc[-1] - c2.iloc[-1]))
R["markets"]["ust_minus_goc_10y_bp"] = round(100 * (dgs10.iloc[-1] - c10.iloc[-1]))
sp = (dgs10 - c10).dropna()
R["markets"]["ust_goc_10y_spread_avg_2010_2019_bp"] = round(100 * sp["2010":"2019"].mean())
R["markets"]["ust_goc_10y_spread_pctile_since2000"] = round(float((sp < sp.iloc[-1]).mean()) * 100)
fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.6))
ax = axes[0]; ax.plot(dgs10["2015":], color=NAVY, lw=1, label="UST 10-yr"); ax.plot(c10["2015":], color=RED, lw=1, label="GoC 10-yr")
ax.set_title("10-yr government yields, %", fontsize=8.5); ax.legend(frameon=False, fontsize=7)
ax = axes[1]; s2 = 100 * sp["2015":]; ax.fill_between(s2.index, s2, 0, color=TEAL, alpha=.6); ax.set_title("UST minus GoC 10-yr spread, bp", fontsize=8.5)
src(axes[0], "FRED (DGS10); Bank of Canada Valet (BD.CDN.10YR.DQ.YLD). Daily.", y=-0.22)
fig.savefig(FIG / "fig6_rates.png"); plt.close(fig)

# ---------------------------------------------------------------- 8. Scenario table (pre-registered mechanics)
CM = 1.5
US_EMB_TFP, US_POT = 0.40, 2.4          # BoC SAP 2026-20: AI ~0.4pp TFP; US potential 2.4% 2027-29
CA_EMB_POT, CA_POT = 0.2, 1.5           # BoC MPR Apr-2026 appendix: AI +0.2pp; SAP 2026-19: 1.5% avg 2027-29
US_NEUT, CA_NEUT = 3.0, 2.75            # midpoints of BoC SAP 2026-21 ranges
tp_now = float(tp.iloc[-1])
scen = {"Low (Acemoglu)": 0.07, "Central (BoC/OECD)": 0.40, "High (Goldman)": 1.00}
rows = []
for name, us_tfp in scen.items():
    ca_tfp = 0.5 * us_tfp
    us_lp, ca_lp = CM * us_tfp, CM * ca_tfp
    us_g = US_POT - CM * US_EMB_TFP + us_lp
    ca_g = CA_POT - CA_EMB_POT + ca_lp
    dg_us, dg_ca = us_lp - CM * US_EMB_TFP, ca_lp - CA_EMB_POT
    for c in (0.5, 1.0, 1.1):
        rows.append({"scenario": name, "c": c, "us_ai_tfp_pp": us_tfp, "us_ai_lp_pp": us_lp, "us_potential_growth": us_g,
                     "ca_ai_tfp_pp": ca_tfp, "ca_ai_lp_pp": ca_lp, "ca_potential_growth": ca_g,
                     "us_d_rstar": c * dg_us, "ca_d_rstar_domestic": c * dg_ca,
                     # illustrative (logged deviation): Canada r* moves half with domestic g, half with US r*
                     "ca_d_rstar_with_50pct_us_spillover": 0.5 * c * dg_ca + 0.5 * c * dg_us,
                     "us_nominal_neutral": US_NEUT + c * dg_us, "ca_nominal_neutral": CA_NEUT + c * dg_ca,
                     "us_10y_fair": US_NEUT + c * dg_us + tp_now})
sc_df = pd.DataFrame(rows)
sc_df["ca_10y_fair_domestic"] = sc_df.ca_nominal_neutral + tp_now  # same term premium (illustrative)
sc_df["ust_goc_neutral_gap_bp"] = 100 * (sc_df.us_nominal_neutral - sc_df.ca_nominal_neutral)
sc_df.round(3).to_csv(OUT / "scenarios.csv", index=False)
R["scenarios_c1"] = sc_df[sc_df.c == 1.0].round(2).to_dict(orient="records")
R["scenarios_all"] = sc_df.round(2).to_dict(orient="records")
R["kw_tp_used"] = round(tp_now, 2)
# scenario fan chart: US 10y fair under c=1 vs market
fig, ax = plt.subplots(figsize=(7.2, 2.5))
s1 = sc_df[sc_df.c == 1.0]
y = np.arange(len(s1))
lo = sc_df.groupby("scenario", sort=False).us_10y_fair.min().values; hi = sc_df.groupby("scenario", sort=False).us_10y_fair.max().values
ax.barh(y, hi - lo, left=lo, color=GREY, alpha=.5, height=.5, label="Range across c = 0.5-1.1")
ax.axvspan(2.5 + tp_now, 3.5 + tp_now, color=TEAL, alpha=.12, label="BoC US neutral range 2.50-3.50% + term premium")
ax.plot(s1.us_10y_fair, y, "o", color=NAVY, label="c = 1 (HLW)")
ax.axvline(float(lr.iloc[-1]) + tp_now, color=GOLD, ls=":", lw=1.4, label=f"FOMC longer-run median {lr.iloc[-1]:.1f}% + term premium")
ax.axvline(dgs10.iloc[-1], color=RED, ls="--", lw=1.2, label=f"UST 10-yr {dgs10.iloc[-1]:.2f}% ({dgs10.index[-1].date()})")
ax.set_yticks(y, s1.scenario); ax.set_xlabel("Implied 10-yr fair value, % (neutral + current Kim-Wright term premium)")
ax.legend(frameon=False, fontsize=6.5, loc="center left", bbox_to_anchor=(1.0, 0.5))
src(ax, y=-0.32, text="Author's scenario model (outputs/scenarios.csv); BoC SAP 2026-20/21; FRED (DGS10, THREEFYTP10).")
fig.savefig(FIG / "fig7_scenarios.png"); plt.close(fig)

# ---------------------------------------------------------------- 9. Inflation and policy snapshot
pce, cpi = fred("PCEPILFE"), fred("CPIAUCSL")
cc = pd.read_csv(RAW / "boc_valet_cpi.csv", parse_dates=["date"]).set_index("date").astype(float)
ca_yoy = 100 * (cc.STATIC_INFLATIONCALC / cc.STATIC_INFLATIONCALC.shift(12) - 1)
R["inflation"] = {"us_core_pce_yoy": (round(100 * (pce.iloc[-1] / pce.iloc[-13] - 1), 2), str(pce.index[-1].date())),
                  "us_cpi_yoy": (round(100 * (cpi.iloc[-1] / cpi.iloc[-13] - 1), 2), str(cpi.index[-1].date())),
                  "ca_cpi_yoy": (round(ca_yoy.dropna().iloc[-1], 2), str(ca_yoy.dropna().index[-1].date())),
                  "ca_cpi_trim": (cc.CPI_TRIM.dropna().iloc[-1], str(cc.CPI_TRIM.dropna().index[-1].date())),
                  "ca_cpi_median": (cc.CPI_MEDIAN.dropna().iloc[-1], str(cc.CPI_MEDIAN.dropna().index[-1].date()))}
chg = onr[onr.diff() != 0]
R["boc_rate_changes_since_2025"] = {str(k.date()): float(v) for k, v in chg["2025":].items()}
R["fomc_longrun_path"] = {str(k.date()): float(v) for k, v in lr["2025":].items()}
R["effr_monthly_2026"] = {str(k.date()): float(v) for k, v in ff["2026":].items()}
# Canada AI adoption (StatCan CSBC, share of businesses using AI to produce goods/services, last 12 months)
adopt = {"Q2 2024": 6.1, "Q2 2025": 12.2, "Q2 2026": 19.2}
fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.4))
ax = axes[0]; ax.bar(list(adopt), list(adopt.values()), color=[GREY, TEAL, NAVY], width=.55)
for i, v in enumerate(adopt.values()): ax.text(i, v + .4, f"{v}%", ha="center", fontsize=8)
ax.set_title("Canada: businesses using AI (last 12 months), %", fontsize=8.5)
src(ax, "StatCan CSBC (11-621-M 2025008, 2026010); FRED (PCEPILFE); Bank of Canada Valet (CPI_TRIM).", y=-0.24)
ax = axes[1]
ax.plot(100 * (pce / pce.shift(12) - 1)["2022":], color=NAVY, lw=1.4, label="US core PCE, y/y")
ax.plot(cc.CPI_TRIM["2022":], color=RED, lw=1.4, label="Canada CPI-trim, y/y")
ax.axhline(2, color="k", lw=.6, ls=":"); ax.legend(frameon=False, fontsize=7); ax.set_title("Underlying inflation, %", fontsize=8.5)
fig.savefig(FIG / "fig8_adoption_inflation.png"); plt.close(fig)

(OUT / "results.json").write_text(json.dumps(R, indent=2, default=str))
print(json.dumps({k: R[k] for k in ["T1", "T2", "T3", "T4", "T5", "hlw_latest", "markets", "kw_tp_used"]}, indent=1))
print(ga.round(2).to_string())
print(sc_df[sc_df.c == 1.0].round(2).T.to_string())
