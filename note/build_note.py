"""Builds the flagship PDF from outputs/results.json + figures. Every computed number is read from
results.json; published figures are cited inline (see SOURCES.md for page references)."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
r = json.loads((ROOT / "outputs/results.json").read_text()); v = r["v2"]
ga = {(x["country"], x["period"]): x for x in r["growth_accounting"]}
m, inf, h, a = r["markets"], r["inflation"], r["hlw_latest"], v["anchors"]
S = {x["scenario"].split(" ")[0]: x for x in r["scenarios_c1"]}; allsc = r["scenarios_all"]
def f(x, d=2): return f"{x:.{d}f}"
def rng(key, name):
    vv = [x[key] for x in allsc if x["scenario"].startswith(name)]; return f"{min(vv):.2f}&ndash;{max(vv):.2f}"
uslast, calast = r["us_last_year"], r["ca_last_year"]
U = lambda p: ga[("US", p)]; C = lambda p: ga[("Canada", p)]
T1, T2, T3, T4, T5 = r["T1"], r["T2"], r["T3"], r["T4"], r["T5"]
T6, T7, T8, T9, T10 = v["T6"], v["T7"], v["T8"], v["T9"], v["T10"]
TESTS = [T1, T2, T3, T4, T5, T6, T7, T8, T9, T10]
fig = lambda n: (ROOT / "figures" / n).as_uri()
impl = m["us10"]["value"] - r["kw_tp_used"]
lr, boc, g = r["fomc_longrun_path"], r["boc_rate_changes_since_2025"], v["ifr_global"]
PF = lambda b: "PASS" if b else "FAIL"
us_tfp_now, us_tfp_pre = U(f"2019-{uslast}")["tfp"], U("2004-2019")["tfp"]
ca_mfp_now = C(f"2019-{calast}")["tfp"]
npass = sum(int(t["pass"]) for t in TESTS)
def F(name, cap): return f'<div class="fig"><div class="cap">{cap}</div><img src="{fig(name)}"></div>'
def F2(n1, c1, n2, c2): return f'<div class="two"><div>{F(n1, c1)}</div><div>{F(n2, c2)}</div></div>'

html = f"""<html><head><meta charset="utf-8"><link rel="stylesheet" href="style.css"></head><body>
<div class="kicker">Global Macro, Rates &amp; Cross-Asset Strategy | US, Canada, China | AI, Robotics &amp; Productivity</div>
<h1>Robots, Compute and r*: The AI&ndash;Robotics Productivity Boom Is Real, American, and Already Priced at the Long End</h1>
<div class="byline">Sherif Morsi | Flagship macro research paper | 16 December 2026 | Data to 15 December 2026 | Code, data and pre-registration in the accompanying Git repository</div>

<div class="view"><b>The call.</b> The AI-and-robotics investment wave is lifting US productivity: output per hour is up {f(T2['us_lp_2019Q4_latest'])}% a year since 2019 and TFP growth has nearly doubled. That justifies a higher US neutral rate, near 3.0&ndash;3.4% nominal.
<b>But the long end already prices more than that.</b> At {f(m['us10']['value'])}%, the 10-year Treasury implies a neutral rate near {f(impl,1)}%, close to our high, Goldman-style scenario ({f(S['High']['us_nominal_neutral'],1)}%).
Canada is missing the boom (productivity {f(T3['ca_lp_2019Q4_latest'])}% a year) while importing the higher global cost of capital.
<b>Positioning:</b> US 2s10s steepeners; fade the {m['ust_minus_goc_10y_bp']} bp UST&ndash;GoC 10-year spread; structurally long USD/CAD; and overweight the AI &ldquo;picks and shovels&rdquo; (compute, power and grid, automation) over long-duration bonds, with Canadian banks neutral.</div>

<table class="keynums"><tr><th>Trade (12&ndash;18 m)</th><th class="num">Now</th><th class="num">Target</th><th>Why (one line)</th><th>Invalidation (evidence first)</th></tr>
<tr><td><b>US 2s10s steepener</b></td><td class="num">{a['us_2s10s_now']} bp</td><td class="num">60 bp</td><td>Higher r* and term premium at the long end; front end set by the cycle. 1990&ndash;2019 median {a['us_2s10s_median_1990_2019']} bp</td><td>Core PCE &gt; 3.5% with further Fed hikes (bear flattening); curve &lt; &minus;10 bp</td></tr>
<tr><td><b>UST&ndash;GoC 10y spread tightener</b></td><td class="num">{m['ust_minus_goc_10y_bp']} bp</td><td class="num">80 bp</td><td>{m['ust_goc_10y_spread_pctile_since2000']}th percentile since 2000; the r* gap justifies only {S['Central']['ust_goc_neutral_gap_bp']:.0f}&ndash;{S['High']['ust_goc_neutral_gap_bp']:.0f} bp</td><td>US productivity &gt; 3% y/y for 4 quarters; spread &gt; 160 bp (above the {a['spread_max_since_2000']} bp post-2000 high)</td></tr>
<tr><td><b>Long USD/CAD (structural)</b></td><td class="num">{f(a['usdcad_now_monthly'],3)}</td><td class="num">hold</td><td>{f(abs(T3['gap_pp']))} pp a year productivity gap; Canada GDP per capita fell from {T10['ca_as_pct_of_us_2019']}% to {T10['ca_as_pct_of_us_2025']}% of the US level</td><td>Canada productivity &gt; 1.5% y/y for 2 quarters; spread compresses via lower US yields</td></tr>
<tr><td><b>AI picks-and-shovels equities vs long bonds</b></td><td class="num">&ndash;</td><td class="num">OW</td><td>Tech capex = {f(T7['tech_contrib_last4q_pp'])} pp of US GDP growth ({T7['share_of_gdp_growth_last4q_pct']:.0f}% of it); labour share down {f(abs(T8['change']),1)} pts</td><td>Hyperscaler capex guides cut; productivity back below 1.5% (the low case favours duration)</td></tr></table>

<h3>Key findings</h3>
<ul>
<li><b>The capex engine is macro-sized.</b> Investment in information-processing equipment and software contributed {f(T7['tech_contrib_last4q_pp'])} pp to US real GDP growth over the past four quarters, against {f(T7['tech_contrib_2015_2019_pp'])} pp in 2015&ndash;19: {T7['share_of_gdp_growth_last4q_pct']:.0f}% of {f(T7['gdp_growth_last4q'],1)}% growth. The four largest hyperscalers guide to about US$730bn of 2026 capex.</li>
<li><b>Robots are the physical half of the shock, and China owns the volume.</b> Global installations hit a record {g['global_installations_2025']:,.0f} in 2025; China installed {g['china_installations_2025']:,.0f} ({g['china_share_global_installations_2025']:.0f}% of the world, {v['china_installs_vs_us_x']}x the US), and Chinese brands now hold {g['china_domestic_supplier_share_2025']:.0f}% of their home market. US robot density (323) is {v['us_vs_canada_density_gap_pct']:.0f}% above Canada's (242).</li>
<li><b>The gains go to capital first.</b> The US nonfarm labour share fell from {T8['labour_share_2019Q4']} to {T8['labour_share_latest']} (2017 = 100) while median real weekly earnings rose only {f(v['real_median_weekly_earnings_growth_2019Q4_latest_pa'])}% a year. That raises the return on capital, which in theory raises r*.</li>
<li><b>Power is the binding constraint.</b> US electricity CPI is running at {f(T9['electricity_cpi_yoy'])}% y/y versus {f(T9['electricity_cpi_yoy_avg_2015_2019'])}% on average in 2015&ndash;19.</li>
<li><b>Honest negatives.</b> The pre-registered productivity-to-real-yield regression <b>fails</b> (slope {f(T4['full']['slope'])}, p = {f(T4['full']['p'])}). The ageing-to-automation link is positive but statistically weak (rho = {T6['spearman_rho']}, p = {T6['p']}). Score: {npass} of 10 pre-registered tests pass by their rule, one decisive failure, and two passes that are economically thin.</li>
</ul>

<div class="pb"></div>
<h2>1. What is priced versus what we think</h2>
<table><tr><th>Question</th><th>Market / consensus (fact)</th><th>Our view (judgement)</th></tr>
<tr><td>Neutral rate</td><td>UST 10-yr {f(m['us10']['value'])}% minus Kim-Wright term premium {f(r['kw_tp_used'])}% &rArr; about {f(impl,1)}%. FOMC longer-run dot {lr['2026-12-09']}% (from {lr['2025-12-10']}% a year ago). BoC staff: US 2.50&ndash;3.50%.</td><td>Central {f(S['Central']['us_nominal_neutral'])}%, high {f(S['High']['us_nominal_neutral'])}%. The long end prices close to our high case.</td></tr>
<tr><td>US&ndash;Canada divergence</td><td>UST&ndash;GoC 10-yr {m['ust_minus_goc_10y_bp']} bp; post-2000 median {a['spread_median_since_2000']} bp, high {a['spread_max_since_2000']} bp.</td><td>A structural gap is right, but r* justifies {S['Central']['ust_goc_neutral_gap_bp']:.0f}&ndash;{S['High']['ust_goc_neutral_gap_bp']:.0f} bp. The rest is US cyclical premium that should fade.</td></tr>
<tr><td>AI and robotics as productivity</td><td>Estimates of the AI effect on annual TFP range from 0.07 pp (Acemoglu) to about 1 pp (Goldman). BoC staff use about 0.4 pp.</td><td>Central 0.4 pp for the US, half that for Canada. Robots add a capital-deepening channel that is real but slow.</td></tr>
<tr><td>Curve</td><td>US 2s10s {m['us_2s10s_bp']} bp; Canada {m['ca_2s10s_bp']} bp.</td><td>The US curve is too flat for a higher-r*, higher-term-premium world.</td></tr></table>

<h2>2. The data: a US productivity break, a Canadian stall</h2>
<p>US nonfarm business output per hour stood at {r['us_lp_index_latest']} in 2026Q3 (2019Q4 = 100), growing {f(T2['us_lp_2019Q4_latest'])}% a year against {f(T2['us_lp_2004Q4_2019Q4'])}% in 2004&ndash;19 (test T2: {PF(T2['pass'])}, +{f(T2['difference_pp'])} pp).
Canada's business sector reached only {r['ca_lp_index_latest']}, or {f(T3['ca_lp_2019Q4_latest'])}% a year (T3: {PF(T3['pass'])}). Over the past year US productivity grew {f(r['us_lp_yoy_latest'])}% and Canada's {f(r['ca_lp_yoy_latest'])}%.
Canadian adoption is accelerating from a low base: 6.1% of businesses used AI in 2024Q2, 12.2% in 2025Q2 and 19.2% in 2026Q2 (StatCan CSBC).</p>
{F('fig2_lp_us_canada.png', 'Figure 1. Labour productivity, US vs Canada (index, 2019Q4 = 100)')}

<h2>3. The engine: AI compute, robots and power</h2>
<p><b>Compute.</b> BEA data show that information-processing equipment ({f(T7['ipe_last4q'])} pp) and software ({f(T7['software_last4q'])} pp) together added {f(T7['tech_contrib_last4q_pp'])} pp a year to US real GDP growth over the four quarters to {T7['last_quarter'][:7]}.
That is more than three times their 2015&ndash;19 average of {f(T7['tech_contrib_2015_2019_pp'])} pp (T7: {PF(T7['pass'])}). Company guidance compiled from Q3 2026 releases puts 2026 capex at Microsoft about $170bn, Alphabet $195&ndash;205bn, Meta $135&ndash;145bn and Amazon about $220bn, roughly <b>$730bn</b> in total, with $208.8bn spent in Q3 alone.
Definitions differ: some include finance leases and Amazon's figure is company-wide. In growth-accounting terms, the BLS contribution of information-processing-equipment intensity to labour productivity was {v['ipe_intensity_contrib_lp']['2025']} pp in 2025.</p>
<p><b>Robots.</b> IFR's World Robotics 2026 reports a record {g['global_installations_2025']:,.0f} industrial-robot installations in 2025 (+11%) and an operating stock of {g['global_operational_stock_2025']:,.0f}, with installations forecast at {g['global_installations_2026f']:,.0f} in 2026 and {g['global_installations_2029f']:,.0f} by 2029.
The US is now the second-largest market, ahead of Japan ({g['us_installations_2025']:,.0f}, +12%), and IFR credits &ldquo;reshoring policy&rdquo; (press conference, p. 17). Humanoids remain pre-commercial: nearly {g['humanoids_sold_2025']:,.0f} were sold in 2025, and more than half of the {g['humanoid_makers']:.0f} manufacturers IFR identifies are Chinese (pp. 32&ndash;33).</p>
{F('fig9_robots.png', 'Figure 2. Robot density (2025) and installations (2025): density is led by Korea, volume by China')}
{F2('fig10_capex.png', 'Figure 3. Tech capex as a GDP growth driver', 'fig11_ageing.png', 'Figure 4. Ageing and automation (test T6)')}
<p><b>Why robots, and why now?</b> Demographics. Economies with older populations automate more (Figure 4): Spearman rho = {T6['spearman_rho']} across the {T6['n']} economies with published IFR density figures (T6: {PF(T6['pass'])} by sign, p = {T6['p']}).
We read it as directionally right but statistically weak; Singapore and Korea automate well ahead of their age structure.
<b>Power.</b> Compute needs electricity. US electricity CPI is up {f(T9['electricity_cpi_yoy'])}% y/y against headline CPI of {f(T9['cpi_yoy'])}% (T9: {PF(T9['pass'])}, by a hair) and a 2015&ndash;19 average of {f(T9['electricity_cpi_yoy_avg_2015_2019'])}%.
Electric-power output is up only {f(v['electric_power_ip_yoy'])}% y/y, so power is where AI demand shows up in prices before it shows up in productivity.</p>

<h2>4. Growth accounting: TFP, capital deepening and labour</h2>
<p><i>Labour-productivity growth = capital-intensity contribution + labour-composition contribution + TFP growth</i>, from BLS and StatCan indices (annualised log changes; the three components sum exactly). AI and robots enter through both capital deepening and TFP.</p>
<p><b>Readings.</b> US TFP growth rose from {f(us_tfp_pre)}% (2004&ndash;19) to {f(us_tfp_now)}% (2019&ndash;{uslast}), half the acceleration of the 1995&ndash;2004 ICT boom. Capital deepening added {f(U(f'2019-{uslast}')['capital_intensity'] - U('2004-2019')['capital_intensity'])} pp.
Canada's problem is TFP ({f(ca_mfp_now)}% a year over 2019&ndash;{calast}) and collapsing capital deepening ({f(C(f'2019-{calast}')['capital_intensity'])}%). Canada did share the ICT boom, though: ICT capital grew {f(r['ca_ict_capital_growth_1995_2004'])}% a year over 1995&ndash;2004 and MFP turned positive, so a lag is not destiny.
<b>Caveat:</b> the US break began in 2020, before generative AI. Post-pandemic reallocation and new business formation are rival explanations that these data cannot separate.</p>
{F('fig1_growth_accounting.png', 'Figure 5. Labour-productivity growth decomposition, % a year')}
<table><tr><th>% a year</th><th class="num">Labour productivity</th><th class="num">Capital deepening</th><th class="num">Labour composition</th><th class="num">TFP / MFP</th></tr>
""" + "".join(f"<tr><td>{x['country']} {x['period']}</td><td class='num'>{f(x['labour_productivity'])}</td><td class='num'>{f(x['capital_intensity'])}</td><td class='num'>{f(x['labour_composition'])}</td><td class='num'>{f(x['tfp'])}</td></tr>" for x in r["growth_accounting"]) + f"""</table>


<h2>5. History: electrification and the 1990s ICT boom</h2>
<p>David (1990) shows that the dynamo paid off only after factories were redesigned around it. Goldman Sachs (2023, p. 13) finds that labour-productivity growth rose by about 1.5 pp a year in the decade after both the electric motor and the PC took off.
On BLS data, US productivity grew {f(r['us_lp_1995Q4_2004Q4'])}% a year in 1995Q4&ndash;2004Q4 against {f(r['us_lp_1973Q4_1995Q4'])}% before. TFP went from {f(r['tfp_growth_1973_1995'])}% to {f(r['tfp_growth_1995_2004'])}%, then fell back to {f(r['tfp_growth_2004_2019'])}%.
In test T1 ({PF(T1['pass'])}), TFP explains {int(round(100*T1['tfp_share_of_acceleration']))}% of the {f(T1['lp_acceleration_pp'])} pp acceleration.
<b>Three lessons:</b> booms show up first in capex; they fade after about a decade; and the 1990s boom barely moved estimated r* in real time (HLW US r* {f(T5['r_us_1995Q4'])}% &rarr; {f(T5['r_us_2004Q4'])}%, T5 {PF(T5['pass'])} by sign but economically negligible).</p>
<table><tr><th>Study</th><th>Headline estimate (page)</th><th class="num">Annual TFP</th></tr>
<tr><td>Acemoglu (2024), NBER WP 32487</td><td>TFP &le; 0.71% over 10 yrs, about 0.07% a year (PDF p. 5); &lt; 0.55% with hard tasks (p. 1)</td><td class="num">0.07 pp</td></tr>
<tr><td>Filippucci, Gal &amp; Schief (2024), OECD</td><td>TFP +0.25&ndash;0.6 pp; labour productivity +0.4&ndash;0.9 pp (pp. 4, 11)</td><td class="num">0.25&ndash;0.6</td></tr>
<tr><td>BoC SAP 2026-20 (de Munnik et al.)</td><td>US TFP about +0.4 pp a year over 10 yrs; euro area 0.2 pp</td><td class="num">0.4 pp</td></tr>
<tr><td>Hatzius et al., Goldman Sachs (2023)</td><td>Labour productivity &ldquo;just under 1&frac12;pp&rdquo; (p. 1); range 0.3&ndash;3.0 pp (p. 14)</td><td class="num">about 1.0*</td></tr>
<tr><td>Brynjolfsson, Li &amp; Raymond (2024)</td><td>+15% issues resolved per hour; about +30% for less-experienced agents (pp. 1, 3)</td><td class="num">micro</td></tr>
<tr><td>IMF (2024)</td><td>About 40% of global jobs exposed; about 60% in advanced economies</td><td class="num">exposure</td></tr></table>
<p class="small">*1.5 pp of labour productivity &divide; OECD capital multiplier 1.5 (OECD 2024, p. 11). Page numbers are PDF pages.</p>
{F('fig3_tfp_long.png', 'Figure 6. US TFP, trailing 10-year growth, % a year')}


<h2>6. From productivity to the neutral rate</h2>
<p><b>The framework, in one line.</b> <i>r* = c&middot;g + z</i> (Laubach-Williams): the natural real rate equals trend growth <i>g</i> times a sensitivity <i>c</i>, plus everything else (<i>z</i>: saving, demographics, safe-asset demand, fiscal policy).
The intuition is that faster expected income growth makes households save less and capital earn more, so the real rate rises. HLW fix c = 1 (HLW 2023, PDF p. 43); the LW-type estimate is 1.10&ndash;1.13 (Table A2, PDF p. 54).
An AI shock therefore maps as &Delta;r* = c&middot;&Delta;g, where &Delta;g = 1.5 &times; the AI TFP boost and c &isin; {{0.5, 1.0, 1.1}}.
<b>Inconvenient fact:</b> HLW currently puts US r* at {f(h['r_us'])}% (g = {f(h['g_us'])}%, z = {f(h['z_us'])}), <i>below</i> Canada's {f(h['r_ca'])}%. We show it rather than hide it; HLW's own final-observation r* standard error is about 1.6 pp.</p>
<div class="warn"><b>Pre-registered test T4: {PF(T4['pass'])}.</b> OLS of the US real 10-yr yield (GS10 minus LW inflation expectations) on trailing 10-yr productivity growth, {T4['full']['start'][:4]}&ndash;2026, Newey-West (8 lags).
Full sample: slope {f(T4['full']['slope'])} (s.e. {f(T4['full']['se'])}, p = {f(T4['full']['p'])}, n = {T4['full']['n']}). 1971&ndash;99: {f(T4['1971_1999']['slope'])}; 2000&ndash;26: +{f(T4['2000_2026']['slope'])} (p &lt; 0.001); non-overlapping 5-yr changes: {f(T4['robust_5y_changes']['slope'])} (p = {f(T4['robust_5y_changes']['p'])}).
<b>So:</b> the growth-to-rates link is a model assumption, not a robust regularity. That is why we carry c = 0.5, prefer relative-value and curve trades to outright duration, and size modestly.</div>
{F('fig4_hlw.png', 'Figure 7. HLW natural-rate estimates and trend growth (real, %)')}

{F('fig5_real_rate_vs_lp.png', 'Figure 8. US real 10-year yield vs trailing 10-year productivity growth')}

<h2>7. Scenarios: low, central and high AI</h2>
<p>We start from the official baselines, which already embed AI (US potential 2.4% with about 0.4 pp of AI TFP, per SAP 2026-20; Canada 1.5% with +0.2 pp from AI, per MPR April 2026 and SAP 2026-19).
We strip the embedded AI effect, add each scenario's, and shift the midpoints of the BoC neutral ranges (US 3.00%, Canada 2.75%) by c&middot;&Delta;g. Fair value = neutral + current term premium ({f(r['kw_tp_used'])}%), a long-run anchor rather than a 12-month forecast.</p>
<table class="split"><thead><tr><th>c = 1</th><th class="num">Low (Acemoglu)</th><th class="num">Central (BoC/OECD)</th><th class="num">High (Goldman)</th></tr></thead>
<tr><td>US AI boost: TFP / labour productivity, pp</td><td class="num">{S['Low']['us_ai_tfp_pp']} / {f(S['Low']['us_ai_lp_pp'])}</td><td class="num">{S['Central']['us_ai_tfp_pp']} / {f(S['Central']['us_ai_lp_pp'])}</td><td class="num">{S['High']['us_ai_tfp_pp']} / {f(S['High']['us_ai_lp_pp'])}</td></tr>
<tr><td>US potential growth, %</td><td class="num">{f(S['Low']['us_potential_growth'])}</td><td class="num">{f(S['Central']['us_potential_growth'])}</td><td class="num">{f(S['High']['us_potential_growth'])}</td></tr>
<tr><td>US nominal neutral, % (&Delta; vs anchor)</td><td class="num">{f(S['Low']['us_nominal_neutral'])} ({f(S['Low']['us_d_rstar'])})</td><td class="num">{f(S['Central']['us_nominal_neutral'])} ({f(S['Central']['us_d_rstar'])})</td><td class="num">{f(S['High']['us_nominal_neutral'])} (+{f(S['High']['us_d_rstar'])})</td></tr>
<tr><td>US 10-yr fair value, % (c = 0.5&ndash;1.1)</td><td class="num">{f(S['Low']['us_10y_fair'])} ({rng('us_10y_fair','Low')})</td><td class="num">{f(S['Central']['us_10y_fair'])}</td><td class="num">{f(S['High']['us_10y_fair'])} ({rng('us_10y_fair','High')})</td></tr>
<tr><td>Canada AI boost: TFP / labour productivity, pp</td><td class="num">{f(0.5*S['Low']['us_ai_tfp_pp'],3)} / {f(0.75*S['Low']['us_ai_tfp_pp'],3)}</td><td class="num">{S['Central']['ca_ai_tfp_pp']} / {f(S['Central']['ca_ai_lp_pp'])}</td><td class="num">{S['High']['ca_ai_tfp_pp']} / {f(S['High']['ca_ai_lp_pp'])}</td></tr>
<tr><td>Canada potential growth / nominal neutral, %</td><td class="num">{f(S['Low']['ca_potential_growth'])} / {f(S['Low']['ca_nominal_neutral'])}</td><td class="num">{f(S['Central']['ca_potential_growth'])} / {f(S['Central']['ca_nominal_neutral'])}</td><td class="num">{f(S['High']['ca_potential_growth'])} / {f(S['High']['ca_nominal_neutral'])}</td></tr>
<tr><td>Canada &Delta;r*: domestic / with 50% US pass-through, pp</td><td class="num">{f(S['Low']['ca_d_rstar_domestic'])} / {f(S['Low']['ca_d_rstar_with_50pct_us_spillover'])}</td><td class="num">+{f(S['Central']['ca_d_rstar_domestic'])} / +{f(S['Central']['ca_d_rstar_with_50pct_us_spillover'])}</td><td class="num">+{f(S['High']['ca_d_rstar_domestic'])} / +{f(S['High']['ca_d_rstar_with_50pct_us_spillover'])}</td></tr>
<tr><td>US minus Canada neutral gap, bp</td><td class="num">{S['Low']['ust_goc_neutral_gap_bp']:.0f}</td><td class="num">{S['Central']['ust_goc_neutral_gap_bp']:.0f}</td><td class="num">{S['High']['ust_goc_neutral_gap_bp']:.0f}</td></tr>
<tr><td>Probability (judgement)</td><td class="num">25%</td><td class="num">55%</td><td class="num">20%</td></tr></table>
{F('fig7_scenarios.png', 'Figure 9. US 10-year fair value by scenario vs market')}
<p><b>Reading.</b> The high case adds {f(S['High']['us_d_rstar'])} pp to US neutral and the low case subtracts {f(abs(S['Low']['us_d_rstar']))} pp. The 10-year at {f(m['us10']['value'])}% sits above the BoC-range band and above the FOMC dot plus term premium ({f(lr['2026-12-09'] + r['kw_tp_used'])}%).
Part of that is cyclical: the funds rate has risen to {f(m['effr_monthly']['value'])}% and core PCE inflation is {f(inf['us_core_pce_yoy'][0])}%. The AI upside is largely in the price.</p>

<h2>8. Inflation, power, term premium and central banks</h2>
<p><b>Demand first, supply later.</b> Productivity is disinflationary in steady state: for given wage growth, unit labour costs rise more slowly. But data centres, chips, grid and robots add to spending years before they add supply.
That is the US mix today: core PCE {f(inf['us_core_pce_yoy'][0])}% y/y, CPI {f(inf['us_cpi_yoy'][0])}%, electricity {f(T9['electricity_cpi_yoy'])}%, and the funds rate raised from {f(r['effr_monthly_2026']['2026-08-01'])}% (Aug) to {f(r['effr_monthly_2026']['2026-11-01'])}% (Nov 2026).
<b>Term premium.</b> The Kim-Wright 10-yr term premium is {f(r['kw_tp_used'])}%. A capex boom financed partly with debt, plus reshoring and fragmented supply chains, adds duration supply and inflation uncertainty, which is the structural case for a higher term premium and a steeper curve.</p>
<p><b>Fed.</b> The longer-run dot has risen from {lr['2025-12-10']}% (Dec 2025) to {lr['2026-12-09']}% (Dec 2026). BoC staff raised the US neutral range to 2.50&ndash;3.50%, &ldquo;supported by investment in artificial intelligence (AI) and its broader adoption&rdquo; (SAP 2026-21).
<b>BoC.</b> The Canadian range is unchanged at 2.25&ndash;3.25%: higher trend productivity is offset by slower population growth. The Bank hiked from 2.25% to {f(boc['2026-10-29'])}% (29 Oct) and {f(boc['2026-12-10'])}% (10 Dec 2026), with CPI-trim at {inf['ca_cpi_trim'][0]}% and CPI-median at {inf['ca_cpi_median'][0]}% (Nov).
Because the BoC treats the US neutral rate as the global proxy, Canada imports AI's higher cost of capital without the productivity that pays for it. We would expect a flatter Canadian policy path than the US one.</p>
{F('fig8_adoption_inflation.png', 'Figure 10. Canadian AI adoption and underlying inflation in both countries')}

<h2>9. Geopolitics: the US&ndash;China robotics and AI race, and what it does to rates and FX</h2>
<p><b>Volume vs frontier.</b> China installed {g['china_share_global_installations_2025']:.0f}% of the world's industrial robots in 2025 and raised its density {g['china_density_growth_2020_2025']:.0f}% over 2020&ndash;25, yet its density (193) is still below Canada's (242) and the US level (323).
Chinese suppliers now hold {g['china_domestic_supplier_share_2025']:.0f}% of China's market, and more than half of the world's humanoid makers are Chinese. The US leads in frontier AI capex ($730bn of guidance). China leads in deploying physical automation at scale.</p>
<p><b>Decoupling is visible in the data.</b> China's share of US goods imports fell from a 12-month peak of {v['china_share_us_imports_12m']['peak']}% ({v['china_share_us_imports_12m']['peak_date'][:7]}) to {v['china_share_us_imports_12m']['latest']}% ({v['china_share_us_imports_12m']['latest_date'][:7]}).
US manufacturing construction spending is ${v['mfg_construction']['latest_saar_bn']}bn (SAAR, {v['mfg_construction']['latest'][:7]}), {v['mfg_construction']['ratio_vs_2015_2019']}x its 2015&ndash;19 average, though down from a ${v['mfg_construction']['peak_bn']}bn peak ({v['mfg_construction']['peak_date'][:7]}).
Manufacturing employment is flat ({v['mfg_employment_k']['2019-12']:,}k in Dec 2019 vs {v['mfg_employment_k']['latest']:,}k in {v['mfg_employment_k']['latest_date'][:7]}): <b>reshoring without jobs is reshoring with robots.</b></p>
{F('fig13_geopolitics.png', 'Figure 11. Decoupling and reshoring: China&rsquo;s share of US imports and US factory construction')}
<p><b>Market transmission.</b> (1) <i>Rates:</i> reshoring capex and defence and industrial policy raise investment demand and duration supply, which means higher r* and term premium. Fragmented supply chains also make goods inflation more volatile, which supports a steeper curve.
(2) <i>FX:</i> AI capex pulls global capital into US assets, supporting USD. Canada carries US tariff risk without the capex inflow, which is our structural USD/CAD view. (3) <i>Disinflation offset:</i> China's low-cost automation lowers the price of manufactured goods it exports, but tariffs redirect that disinflation away from the US.</p>

<h2>10. Prosperity: living standards, wages and who captures the gains</h2>
<p><b>The US is pulling away.</b> World Bank real GDP per capita grew {f(T10['us_gdppc_growth_2019_2025'])}% a year in the US and {f(T10['ca_gdppc_growth_2019_2025'])}% in Canada over 2019&ndash;25 (T10: {PF(T10['pass'])}). Canada's level fell from {T10['ca_as_pct_of_us_2019']}% to {T10['ca_as_pct_of_us_2025']}% of America's.
<b>But US workers capture little of it so far.</b> The nonfarm labour share is down {f(abs(T8['change']),1)} index points since 2019Q4 (T8: {PF(T8['pass'])}), and median real weekly earnings rose only {f(v['real_median_weekly_earnings_growth_2019Q4_latest_pa'])}% a year, against productivity at {f(T2['us_lp_2019Q4_latest'])}%.
Canada's business-sector labour share index went from {v['ca_labour_share_index']['2019Q4']} to {v['ca_labour_share_index']['latest']}. BoC staff flag that AI automation could lower the labour share further and raise capital demand, an upside risk to r* (SAP 2026-21, Risks). The political risk of a capital-heavy boom is itself a macro variable: it feeds tax, tariff and industrial-policy shocks.</p>
{F('fig12_prosperity_power.png', 'Figure 12. Real GDP per capita (US vs Canada) and US electricity inflation')}

<h2>11. How to invest it</h2>
<p><b>Cross-asset.</b> The four trades on page 1 express one idea: AI and robots raise US r* and term premium, but the long end already prices the high case, and Canada is a price-taker on global rates without the productivity.</p>
{F('fig6_rates.png', 'Figure 13. 10-year government yields and the UST&ndash;GoC spread')}
<table class="split"><thead><tr><th>Theme</th><th>Evidence in this paper</th><th>Expression (sector, not single names)</th><th>Main risk</th></tr></thead>
<tr><td><b>Compute and semis</b></td><td>IT equipment {f(T7['ipe_last4q'])} pp of GDP growth; about $730bn hyperscaler capex</td><td>Overweight semiconductor and AI-infrastructure equity baskets vs long bonds</td><td>Capex digestion or guide cuts; valuation</td></tr>
<tr><td><b>Power, grid and data-centre infrastructure</b></td><td>Electricity CPI {f(T9['electricity_cpi_yoy'])}% vs {f(T9['electricity_cpi_yoy_avg_2015_2019'])}% in 2015&ndash;19; power output up only {f(v['electric_power_ip_yoy'])}%</td><td>Grid equipment, utilities with load growth, data-centre real assets (core pension-fund infrastructure territory)</td><td>Regulation caps returns; rate sensitivity</td></tr>
<tr><td><b>Automation and robotics</b></td><td>Installations {g['global_installations_2025']:,.0f} &rarr; {g['global_installations_2029f']:,.0f} forecast (2029); US +12%, reshoring</td><td>Industrial-automation baskets with US and reshoring exposure</td><td>Chinese suppliers ({g['china_domestic_supplier_share_2025']:.0f}% at home) squeeze incumbents; Japan &minus;19%, Germany &minus;8%</td></tr>
<tr><td><b>Adopters vs the disrupted</b></td><td>StatCan AI use: information 42.3%, finance 40.4%, professional services 32.4%; IMF about 60% of advanced-economy jobs exposed</td><td>Favour high-adoption, high-margin service sectors; underweight labour-intensive, low-adoption businesses facing wage pressure</td><td>Adoption fails to raise margins (Baumol drag, OECD p. 11)</td></tr>
<tr><td><b>Canadian banks</b></td><td>See below</td><td>Neutral as a group; prefer quality balance sheets</td><td>Credit, not rates</td></tr></table>
<p><b>Canadian banks: rates matter less than credit.</b> RBC discloses that an immediate, sustained 100 bp rate shift moves its 12-month net interest income by +C$399mm (up) / &minus;C$568mm (down), only about 1.1% of FY2026 NII, because its structural &lsquo;tractor&rsquo; hedges reprice deposits and fixed-rate assets slowly (as cited in the author's companion RBC initiation, December 2026, p. 3).
So this paper's rates call (a steeper curve) is a mild positive for margins, not a driver. The channel that matters is the macro one: a productivity-starved Canadian economy importing a higher global neutral rate means weaker income growth and more mortgage-renewal stress.
That report flags C$111.8bn of Canadian Banking retail mortgages renewing in 2029, the peak year (p. 4), and estimates that each +1 pp of unemployment costs about C$0.76 of FY2027E EPS through credit losses (pp. 1, 4). Higher-for-longer global rates with weak Canadian productivity argue for neutral group exposure and a preference for capital strength (RBC CET1 13.3% at 31 Oct 2026, 220 bp above its requirement; p. 1) over cheapness.</p>

<h2>12. What would change our mind, and the full signpost list</h2>
<div class="box"><b>Three signals that would change our view.</b>
(1) <b>US output per hour above 3% y/y for four straight quarters</b>, with TFP above 1.5%: the high case is real, the 10-yr is fair, and we close the spread tightener.
(2) <b>Hyperscaler capex guidance cut</b> (2027 guides below 2026) while productivity slips below 1.5%: the low case, where US duration is the trade.
(3) <b>Canadian productivity above 1.5% y/y for two quarters</b>, with AI adoption above 30% of firms: Canada joins, and we exit long USD/CAD.</div>
<table><tr><th>Signpost</th><th>Now</th><th>&rarr; High</th><th>&rarr; Low</th></tr>
<tr><td>US output per hour</td><td>{f(r['us_lp_yoy_latest'])}% y/y</td><td>&gt; 3% for 4 quarters</td><td>&lt; 1.5% a year</td></tr>
<tr><td>Tech capex contribution to GDP</td><td>{f(T7['tech_contrib_last4q_pp'])} pp (4 quarters)</td><td>&gt; 1.25 pp</td><td>&lt; 0.5 pp</td></tr>
<tr><td>FOMC longer-run dot</td><td>{lr['2026-12-09']}%</td><td>&ge; 3.75%</td><td>back to 3.0%</td></tr>
<tr><td>US core PCE</td><td>{f(inf['us_core_pce_yoy'][0])}%</td><td>falls while productivity holds</td><td>rises with flat productivity</td></tr>
<tr><td>Kim-Wright term premium</td><td>{f(r['kw_tp_used'])}%</td><td colspan="2">&gt; 1.25%: re-anchor fair value (it moves one-for-one)</td></tr>
<tr><td>Robot installations (IFR 2027)</td><td>{g['global_installations_2025']:,.0f}</td><td>above the {g['global_installations_2026f']:,.0f} forecast</td><td>below 2025</td></tr></table>
<p><b>Key risks.</b> (i) Attribution: the US break predates generative AI. (ii) Labour share and inequality cut both ways for r*. (iii) Baumol drag: about 0.1 pp a year of TFP, up to a third of gains with realistic dispersion (OECD 2024, p. 11). (iv) Model risk: T4 failed, and z (fiscal policy, safe assets) may dominate. (v) Geopolitics: tariff escalation or a Taiwan or chip-supply shock would raise inflation and term premium while cutting AI capex.</p>


<h2>13. Methods, data and references</h2>
<p class="small"><b>Methods</b> (all standard and explainable): growth accounting (BLS/StatCan identity); the Laubach-Williams r* identity with a stated c; OLS with Newey-West standard errors; Spearman rank correlation; scenario arithmetic. No machine learning and no black boxes.
<b>Data</b> (pulled 16 Dec 2026 via <code>src/fetch_data.py</code>): 41 FRED series (BLS, BEA, Census, Fed Board, World Bank, OECD); NY Fed HLW/LW workbooks (2026Q3); StatCan 36-10-0206-01 and 36-10-0208-01; Bank of Canada Valet; IFR World Robotics 2026 (hand-entered in <code>data/manual/</code> with page references).
<b>Code:</b> <code>src/analysis.py</code>, <code>src/robotics.py</code> &rarr; <code>outputs/results.json</code>; <code>src/qa_check.py</code> re-derives the key numbers independently.</p>
<div class="box"><b>Pre-registered scorecard</b> (committed to git before analysis): T1 ICT boom TFP-led <b>{PF(T1['pass'])}</b> &middot; T2 US break <b>{PF(T2['pass'])}</b> &middot; T3 Canada lags <b>{PF(T3['pass'])}</b> &middot; T4 productivity &rarr; real yield <b>{PF(T4['pass'])}</b> &middot; T5 r* rose 1995&ndash;2004 <b>{PF(T5['pass'])}</b> (negligible) &middot; T6 ageing &rarr; robots <b>{PF(T6['pass'])}</b> (rho {T6['spearman_rho']}, p {T6['p']}) &middot; T7 tech capex <b>{PF(T7['pass'])}</b> &middot; T8 labour share down <b>{PF(T8['pass'])}</b> &middot; T9 electricity &gt; CPI <b>{PF(T9['pass'])}</b> (by {f(T9['electricity_cpi_yoy']-T9['cpi_yoy'])} pp) &middot; T10 US out-grows Canada <b>{PF(T10['pass'])}</b>. <b>{npass}/10</b> pass by rule; T4 fails; T5, T6 and T9 are thin.</div>
<p class="small"><b>References.</b> Acemoglu (2024), "The Simple Macroeconomics of AI," NBER WP 32487. Alves et al. (2026), BoC SAP 2026-21. Bank of Canada (2026), MPR April 2026, Appendix. Brynjolfsson, Li &amp; Raymond (2024), "Generative AI at Work," arXiv:2304.11771v2 (QJE 2025). Chernoff et al. (2026), BoC SAP 2026-19. David (1990), "The Dynamo and the Computer," AER P&amp;P 80(2): 355&ndash;361. de Munnik et al. (2026), BoC SAP 2026-20. Filippucci, Gal &amp; Schief (2024), OECD AI Papers 29. Georgieva (2024), IMF Blog (IMF SDN 2024/001). GridTilt (30 Oct 2026), compilation of hyperscaler Q3 2026 capex releases. Hatzius et al. (2023), Goldman Sachs Global Economics Analyst. Holston, Laubach &amp; Williams (2023), FRBNY SR 1063. IFR (2026), World Robotics 2026: Executive Summary, press-conference presentation (24 Sep) and robot-density release (12 Nov). Laubach &amp; Williams (2003), REStat 85(4). Morsi (2026), RBC initiation report (companion paper). Statistics Canada (2025, 2026), 11-621-M2025008 and 11-621-M2026010.</p>

<h2>Appendix: data map</h2>
<table class="split"><thead><tr><th style="width:17%">Block</th><th>Series (FRED ID unless noted)</th><th style="width:20%">Publisher</th><th style="width:12%">Used in</th></tr></thead>
<tr><td>Productivity and growth accounting</td><td>OPHNFB, MPU4910062, MFPNFBS, MPU4910152, MPU4910182, MPU4910163; StatCan 36-10-0206-01, 36-10-0208-01</td><td>BLS; Statistics Canada</td><td>&sect;2, &sect;4, &sect;5; T1&ndash;T3</td></tr>
<tr><td>Output, potential and AI capex</td><td>GDPC1, GDPPOT, Y034RY2Q224SBEA (info.-processing equipment), B985RY2Q224SBEA (software)</td><td>BEA; CBO</td><td>&sect;3; T7</td></tr>
<tr><td>Rates, term premium and FX</td><td>DGS10, DGS2, GS10, GS2, DFII10, THREEFYTP10, FEDFUNDS, FEDTARMDLR, EXCAUS, IRLTLT01CAM156N; BoC Valet 10-yr and 2-yr benchmarks, policy rate</td><td>Fed Board; NY Fed/Kim-Wright; OECD; Bank of Canada</td><td>&sect;1, &sect;7, &sect;11</td></tr>
<tr><td>Neutral rate</td><td>HLW and LW current-estimate workbooks (2026Q3)</td><td>NY Fed</td><td>&sect;6; T4, T5</td></tr>
<tr><td>Inflation and power</td><td>PCEPILFE, CPIAUCSL, CUSR0000SEHF01 (electricity CPI), IPG2211S (electric-power output); BoC CPI, CPI-trim, CPI-median</td><td>BEA; BLS; Fed Board; Bank of Canada</td><td>&sect;3, &sect;8; T9</td></tr>
<tr><td>Labour and prosperity</td><td>PRS85006173 (labour share), LES1252881600Q (real median weekly earnings), MANEMP, A939RX0Q048SBEA (real GDP per capita), NYGDPPCAPKDUSA/CAN</td><td>BLS; BEA; World Bank</td><td>&sect;9, &sect;10; T8, T10</td></tr>
<tr><td>Trade and reshoring</td><td>IMPCH, IMP0004, TLMFGCONS</td><td>Census Bureau</td><td>&sect;9</td></tr>
<tr><td>Demographics</td><td>SPPOP65UPTOZS{{USA, CAN, CHN, JPN, KOR, DEU, SGP, MEX}}</td><td>World Bank</td><td>&sect;3; T6</td></tr>
<tr><td>Robots (hand-entered)</td><td>Installations, stock, forecasts, density, supplier shares, humanoids (<code>data/manual/</code>)</td><td>IFR World Robotics 2026</td><td>&sect;3, &sect;9, &sect;11</td></tr></table>
<p class="small">All 41 FRED series and the other files were pulled on 16 Dec 2026 and are committed as a fixed vintage in <code>data/raw/</code> (see <code>manifest.json</code>), so every number in this paper reproduces without a new download.</p>
<h2>Disclosures</h2>
<p class="small"><b>Nature of this document.</b> This is an independent student research paper prepared by Sherif Morsi (BCompSc candidate, Concordia University) for educational and portfolio purposes. It is not investment research produced by a registered dealer or adviser, and it is not a recommendation or solicitation to buy or sell any security, derivative or currency. Views on yields, curves, spreads, currencies, sectors and asset classes are illustrative macro views and should not be acted on. Sector themes are not single-security recommendations and are not supported by a valuation analysis.</p>
<p class="small"><b>Independence and conflicts.</b> The author holds no single-name or derivative positions in instruments discussed; he may hold diversified broad-market index ETFs in personal accounts. He has received no compensation from any institution mentioned. The author starts an internship at National Bank of Canada in 2027; this paper was written independently, uses only public data, and does not represent the views of National Bank or any other employer. The companion RBC initiation is the author's own independent work.</p>
<p class="small"><b>Data and accuracy.</b> All computed figures come from public sources listed in Section 13, downloaded on 16 December 2026, and are reproducible from the accompanying code. Third-party figures are quoted with page references where the source PDF was available. Hyperscaler capex figures are company guidance compiled by a third party; company definitions differ. Data are subject to revision. Scenario probabilities, targets, fair-value anchors and market views are the author's judgement. A pre-registered empirical test of the core mapping failed (Section 6).</p>
<p class="small"><b>Pre-registration.</b> Hypotheses, pass rules and scenario inputs were committed to version control before the analysis code was run; deviations are logged in PREREGISTRATION.md. All results, including unfavourable ones, are reported.</p>
<p class="small"><b>Tools.</b> Analysis in Python (pandas, statsmodels, SciPy, matplotlib). Charts are the author's own. &copy; 2026 Sherif Morsi. Quotation with attribution is permitted.</p>
</body></html>"""
out = ROOT / "note" / "note.html"; out.write_text(html)
from weasyprint import HTML
pdf = ROOT / "note" / "AI_Robotics_Productivity_Neutral_Rate.pdf"
HTML(str(out), base_url=str(ROOT / "note")).write_pdf(str(pdf))
print("wrote", pdf)
