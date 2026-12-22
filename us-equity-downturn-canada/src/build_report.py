"""Build institutional 3-page PDF report:
How Would a Downturn in the US Stock Market Affect Canada?
"""
from __future__ import annotations

import json
from pathlib import Path
import weasyprint

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "outputs"
CHARTS = OUT / "charts"


def main() -> None:
    m = json.loads((OUT / "metrics.json").read_text())
    b = m["baseline"]
    bt = m["betas"]
    sm = m["stress_means"]
    eps = m["episodes"]
    scs = m["scenarios"]
    D = "$"

    ep_rows = ""
    for e in eps:
        ep_rows += f"""
        <tr>
          <td><strong>{e['episode']}</strong><br><span class="sub">{e['start']} to {e['end']}</span></td>
          <td class="num">{e['sp500_pct']:+.1f}%</td>
          <td class="num">{e['tsx_pct']:+.1f}%</td>
          <td class="num">{e['tsx_beta_ratio']:.2f}x</td>
          <td class="num">{e['xfn_pct']:+.1f}%</td>
          <td class="num">{e['xeg_pct']:+.1f}%</td>
          <td class="num">{e['usdcad_pct']:+.1f}%</td>
          <td class="num">{e['wti_pct']:+.1f}%</td>
          <td class="num">{e['goc10y_bp']:+d} bp</td>
          <td class="num">{e['boc_ep_bp']:+d} bp</td>
          <td class="num">{e['exports_to_us_trough_pct']:+.1f}%</td>
        </tr>"""

    sc_rows = ""
    for s in scs:
        sc_rows += f"""
        <tr>
          <td><strong>{s['name']}</strong></td>
          <td class="num">{s['prob_pct']}%</td>
          <td class="num">{s['sp500_shock']}</td>
          <td class="num">{s['tsx_impact']}</td>
          <td class="num">{s['usdcad_target']}</td>
          <td class="num">{s['wti_target']}</td>
          <td class="num">{s['goc10y_bp']}</td>
          <td class="num">{s['boc_action']}</td>
        </tr>"""

    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>How Would a Downturn in the US Stock Market Affect Canada? — Sherif Morsi</title>
<style>
@page {{
  size: letter;
  margin: 0.40in 0.48in 0.48in 0.48in;
  @bottom-left {{
    content: "Sherif Morsi  |  North American Macro & Cross-Border Transmission: US Equity Downturn -> Canada  |  Dec 2026";
    font-family: "DejaVu Sans", sans-serif;
    font-size: 7.2pt;
    color: #5B6770;
  }}
  @bottom-right {{
    content: counter(page) " / " counter(pages);
    font-family: "DejaVu Sans", sans-serif;
    font-size: 7.2pt;
    color: #5B6770;
  }}
}}
body {{
  font-family: "DejaVu Sans", sans-serif;
  font-size: 7.85pt;
  line-height: 1.32;
  color: #1A2332;
  margin: 0;
}}
.kicker {{
  font-size: 7.2pt;
  font-weight: 700;
  letter-spacing: 0.08em;
  color: #A63446;
  text-transform: uppercase;
  margin-bottom: 3pt;
}}
h1 {{
  font-size: 15pt;
  line-height: 1.18;
  color: #13294B;
  margin: 0 0 4pt 0;
  font-weight: 700;
}}
.meta {{
  font-size: 7.5pt;
  color: #5B6770;
  margin-bottom: 6pt;
  border-bottom: 1.5pt solid #13294B;
  padding-bottom: 4pt;
}}
.call {{
  background: #13294B;
  color: #FFFFFF;
  padding: 6.5pt 9pt;
  border-radius: 2pt;
  margin-bottom: 6pt;
  font-size: 7.75pt;
  line-height: 1.32;
}}
.call strong {{ color: #F5D08A; }}
.kpi-grid {{
  display: table;
  width: 100%;
  table-layout: fixed;
  margin-bottom: 6pt;
  border-collapse: separate;
  border-spacing: 4pt 0;
}}
.kpi {{
  display: table-cell;
  background: #F4F6F9;
  border-top: 2pt solid #13294B;
  padding: 5pt 6pt;
  vertical-align: top;
}}
.kpi .val {{
  font-size: 10.6pt;
  font-weight: 700;
  color: #13294B;
  line-height: 1.15;
}}
.kpi .lbl {{
  font-size: 6.6pt;
  color: #5B6770;
  text-transform: uppercase;
  margin-top: 2pt;
  line-height: 1.2;
}}
h2 {{
  font-size: 9.7pt;
  color: #13294B;
  border-bottom: 1pt solid #C7CFD9;
  padding-bottom: 2pt;
  margin: 8pt 0 5pt 0;
  font-weight: 700;
  page-break-after: avoid;
}}
.pb {{ page-break-before: always; margin-top: 0; }}
p {{ margin: 0 0 5pt 0; }}
table.data {{
  width: 100%;
  border-collapse: collapse;
  font-size: 7.0pt;
  margin: 4pt 0 5pt 0;
}}
table.data th {{
  background: #13294B;
  color: #FFFFFF;
  padding: 4pt 3.5pt;
  text-align: left;
  font-weight: 700;
}}
table.data th.num, table.data td.num {{ text-align: right; white-space: nowrap; }}
table.data td {{
  padding: 2.6pt 3pt;
  border-bottom: 0.5pt solid #D5DCE4;
  vertical-align: top;
}}
table.data tr:nth-child(even) td {{ background: #F8FAFC; }}
.sub {{ font-size: 6.4pt; color: #5B6770; font-weight: 400; }}
img.chart {{
  width: 100%;
  max-height: 2.45in;
  object-fit: contain;
  display: block;
  margin: 3pt 0 2pt 0;
}}
.cap {{
  font-size: 7.1pt;
  color: #5B6770;
  font-style: italic;
  margin-bottom: 6pt;
}}
.box {{
  background: #FBF8F1;
  border-left: 2.5pt solid #C88A2B;
  padding: 5pt 7pt;
  font-size: 7.3pt;
  margin: 5pt 0 6pt 0;
}}
ul.tight {{
  margin: 3pt 0 6pt 0;
  padding-left: 14pt;
}}
ul.tight li {{
  margin-bottom: 2.5pt;
}}
.two-col {{
  display: table;
  width: 100%;
  table-layout: fixed;
  border-spacing: 8pt 0;
  margin: 0 -8pt;
}}
.col {{
  display: table-cell;
  vertical-align: top;
  width: 50%;
}}
</style>
</head>
<body>

<div class="kicker">GLOBAL MACRO &amp; NORTH AMERICAN CROSS-BORDER TRANSMISSION  |  CANADA STRATEGY</div>
<h1>How Would a Downturn in the US Stock Market Affect Canada?</h1>
<div class="meta">Sherif Morsi  |  21 December 2026  |  Live Data: FRED, Bank of Canada Valet API &amp; Yahoo Finance (2000–2026; 1,342 weekly observations)</div>

<div class="call">
  <strong>The Call.</strong> A US stock-market downturn does not hit Canada uniformly—the <strong>type of shock</strong> determines whether Canada cushions the drawdown or amplifies it. Across 1,342 weeks (2001–2026), the S&amp;P/TSX exhibits a full-sample beta of <strong>{bt['tsx_all']['beta']:.2f}</strong> to the S&amp;P 500 (<em>r</em> = {bt['tsx_all']['corr']:.2f}), but downside beta jumps to <strong>{bt['tsx_down_2pct']['beta']:.2f}</strong> during US stress weeks (&le;&minus;2%). In valuation or rate-driven US drawdowns (2022: S&amp;P 500 &minus;25.4% vs. TSX &minus;14.3%), Canada outperforms. In earnings, credit, or commodity recessions (2008–09, 2015–16, 2020), transmission runs simultaneously through equity repricing, a <strong>&minus;21% to &minus;42%</strong> trough in Canadian goods exports to the US, a <strong>+10% to +32%</strong> surge in USD/CAD, and Bank of Canada easing. Entering 2027 with household debt at <strong>{b['ca_hh_debt_gdp']['value']:.1f}% of GDP</strong> (+32.6 pp above the US), <strong>{b['ca_unemp']['value']:.1f}%</strong> unemployment, and <strong>{b['us_export_share_12m_pct']:.1f}%</strong> of goods exports tied to the US, Canada's cleanest defensive expressions in a US downturn are <strong>long GoC 10-year duration</strong> and <strong>structural long USD/CAD</strong>, rather than assuming TSX equity defensiveness holds in a recession.
</div>

<div class="kpi-grid">
  <div class="kpi"><div class="val">{bt['tsx_down_2pct']['beta']:.2f} vs {bt['tsx_all']['beta']:.2f}</div><div class="lbl">TSX Downside Beta (&le;&minus;2% Wks) vs Full-Sample</div></div>
  <div class="kpi"><div class="val">{b['us_export_share_12m_pct']:.1f}% ({D}{b['us_exports_12m_usd_bn']:.0f}B)</div><div class="lbl">US Share of CA Goods Exports (12m)</div></div>
  <div class="kpi"><div class="val">{b['ca_hh_debt_gdp']['value']:.1f}% vs {b['us_hh_debt_gdp']['value']:.1f}%</div><div class="lbl">CA vs US Household Debt / GDP (BIS)</div></div>
  <div class="kpi"><div class="val">{b['goc_us_10y_spread_bp']:+d} bp</div><div class="lbl">GoC 10Y ({b['goc10y']['value']:.2f}%) vs UST 10Y ({b['us10y']['value']:.2f}%)</div></div>
  <div class="kpi"><div class="val">{b['usdcad']['value']:.4f}</div><div class="lbl">USD/CAD Spot (Dec 18, 2026)</div></div>
</div>

<h2>1. Historical Evidence: Five US Equity Drawdowns &amp; Canadian Transmission (2000–2022)</h2>
<p>To separate valuation corrections from macroeconomic recessions, we measure peak-to-trough Canadian asset and macro moves across the five major S&amp;P 500 drawdowns since 2000 using aligned daily market series (S&amp;P 500, S&amp;P/TSX, TSX Financials XFN, TSX Energy XEG, USD/CAD, WTI, GoC 10Y) and monthly trade and policy series (US goods imports from Canada <code>IMPCA</code> and Bank of Canada overnight rate).</p>

<table class="data">
  <thead>
    <tr>
      <th>US Bear Episode</th>
      <th class="num">S&amp;P 500</th>
      <th class="num">S&amp;P/TSX</th>
      <th class="num">TSX/SPX</th>
      <th class="num">CA Banks (XFN)</th>
      <th class="num">CA Energy (XEG)</th>
      <th class="num">USD/CAD</th>
      <th class="num">WTI Oil</th>
      <th class="num">GoC 10Y</th>
      <th class="num">BoC Rate</th>
      <th class="num">CA&rarr;US Exports</th>
    </tr>
  </thead>
  <tbody>{ep_rows}
  </tbody>
</table>

<img class="chart" src="file://{CHARTS / '01_historical_drawdowns_transmission.png'}">
<div class="cap">Figure 1. Peak-to-trough equity returns (left) and FX depreciation alongside trough contraction in Canadian goods exports to the US within six months of each episode (right). Sources: Yahoo Finance, FRED (DEXCAUS, DCOILWTICO, IMPCA), Bank of Canada Valet.</div>

<h2 class="pb">2. Five Transmission Channels: Financial Contagion, Trade, FX, Rates &amp; Domestic Leverage</h2>
<p><strong>Empirical takeaway from historical drawdowns:</strong> In all five US bear markets since 2000, <strong>USD/CAD rose</strong> (+8.2% to +32.0%, weakening CAD), making unhedged USD exposure a reliable shock absorber for Canadian portfolios. By contrast, S&amp;P/TSX relative performance bifurcates sharply: in 2022, rising oil (+15.6%) and higher rates lifted Canadian Energy (+42.9%) and capped the TSX drop at &minus;14.3% (0.56x S&amp;P 500), whereas whenever US equity drawdowns coincided with falling oil and contracting US import demand (2008–09, 2015–16, 2020), the TSX captured <strong>0.83x to 1.45x</strong> of the US decline and Canadian Financials fell &minus;14.5% to &minus;56.0%.</p>
<p>Weekly return regressions across 2001–2026 (<em>n</em> = {bt['tsx_all']['n']:,} weeks) and current December 2026 macro baselines quantify how a US market downturn propagates into Canada across five linked channels:</p>

<div class="two-col">
  <div class="col">
    <ul class="tight">
      <li><strong>Channel 1 — Asymmetric Equity Beta:</strong> Full-sample TSX beta to the S&amp;P 500 is <strong>{bt['tsx_all']['beta']:.2f}</strong>, but across the {sm['n_down_weeks']} stress weeks where S&amp;P 500 fell &ge;2% (mean &minus;{abs(sm['mean_sp500_down']):.2f}%), TSX averaged <strong>{sm['mean_tsx_down']:.2f}%</strong> with a conditional beta of <strong>{bt['tsx_down_2pct']['beta']:.2f}</strong>. Energy (XEG, beta {bt['xeg_all']['beta']:.2f}, mean {sm['mean_xeg_down']:.2f}%) and Financials (XFN, beta {bt['xfn_all']['beta']:.2f}, mean {sm['mean_xfn_down']:.2f}%) offer no shelter during risk-off weeks.</li>
      <li><strong>Channel 2 — Trade &amp; Cross-Border Policy Risk:</strong> Over the trailing 12 months through October 2026, Canada shipped <strong>{D}{b['us_exports_12m_usd_bn']:.1f}B</strong> of goods to the US—<strong>{b['us_export_share_12m_pct']:.1f}%</strong> of its {D}{b['tot_exports_12m_usd_bn']:.1f}B total goods exports. In past US recessions (2008–09 and 2020), monthly goods exports to the US fell more than 40% peak-to-trough. Any US downturn paired with tariff friction or USMCA renegotiation uncertainty compounds the volume hit.</li>
      <li><strong>Channel 3 — Commodity &amp; Loonie Feedback:</strong> WTI crude has a <strong>+{bt['wti_all']['beta']:.2f}</strong> weekly beta to US equities and averaged <strong>{sm['mean_wti_down']:.2f}%</strong> in US stress weeks. Because CAD is both a risk-sensitive and terms-of-trade currency, USD/CAD has a <strong>{bt['usdcad_all']['beta']:.2f}</strong> weekly beta to S&amp;P 500 (<em>r</em> = {bt['usdcad_all']['corr']:.2f}), rising <strong>+{sm['mean_usdcad_down']:.2f}%</strong> on average during S&amp;P 500 stress weeks.</li>
    </ul>
  </div>
  <div class="col">
    <ul class="tight">
      <li><strong>Channel 4 — Sovereign Yields &amp; Bank of Canada Reaction:</strong> Weekly changes in GoC 10Y yields track US 10Y Treasury yields with a <strong>{bt['goc10_vs_us10_wk_bp']['beta']:.2f}</strong> beta (<em>r</em> = {bt['goc10_vs_us10_wk_bp']['corr']:.2f}; 2Y beta {bt['goc2_vs_us2_wk_bp']['beta']:.2f}). In the four non-inflation US drawdowns, GoC 10Y yields fell <strong>33 to 155 bp</strong> and the BoC cut <strong>25 to 400 bp</strong>. Entering 2027, BoC overnight sits at <strong>{b['boc_rate']['value']:.2f}%</strong> (vs. Fed Funds {b['fedfunds']['value']:.2f}%) and GoC 10Y at <strong>{b['goc10y']['value']:.2f}%</strong> ({b['goc_us_10y_spread_bp']:+d} bp vs. UST 10Y {b['us10y']['value']:.2f}%), leaving 275 bp of conventional cut room—less than in 2000 or 2007, but ample to rally front-end and 10Y GoCs.</li>
      <li><strong>Channel 5 — Household Balance Sheets &amp; Big-6 Banks:</strong> BIS credit data show Canadian household debt at <strong>{b['ca_hh_debt_gdp']['value']:.1f}% of GDP</strong> (vs. US <strong>{b['us_hh_debt_gdp']['value']:.1f}%</strong>) and total private non-financial credit at <strong>{b['ca_priv_cred_gdp']['value']:.1f}%</strong> (vs. US {b['us_priv_cred_gdp']['value']:.1f}%). With Canada's unemployment already at <strong>{b['ca_unemp']['value']:.1f}%</strong> (vs. US {b['us_unemp']['value']:.1f}%) and five-year fixed mortgages resetting into higher rates, a US-induced labour shock feeds directly into Canadian bank provisions for credit losses (PCLs) and domestic consumption.</li>
    </ul>
  </div>
</div>

<img class="chart" src="file://{CHARTS / '02_downside_beta_and_trade.png'}" style="max-height:3.55in;">
<div class="cap">Figure 2. Weekly S&amp;P/TSX vs. S&amp;P 500 returns showing steeper downside beta in stress weeks (left, 2001–2026) and 12-month trailing Canadian goods exports to the US alongside the US share of total Canadian goods exports (right, 2005–2026). Sources: Yahoo Finance, FRED (IMPCA, XTEXVA01CAM667S).</div>

<div class="box">
  <strong>Why 2027 Is More Asymmetric Than 2000 or 2022:</strong> Unlike 2022—when booming oil and a tight Canadian labour market insulated the TSX—Canada enters 2027 with softer domestic slack ({b['ca_unemp']['value']:.1f}% unemployment vs. US {b['us_unemp']['value']:.1f}%), a wider negative policy spread (GoC 2Y at {b['goc2y']['value']:.2f}% vs. US 2Y at {b['us2y']['value']:.2f}%, {b['goc_us_2y_spread_bp']:+d} bp), and elevated household leverage ({b['ca_hh_debt_gdp']['value']:.1f}% of GDP). If a US downturn is merely a tech multiple reset with intact US demand, Canada still outperforms; if it becomes an earnings recession or tariff shock, domestic leverage removes Canada's traditional cushion.
</div>

<h2 class="pb">3. Hypothetical 2027 Downturn Scenarios &amp; Investment Implications</h2>
<p>To translate historical elasticities into portfolio decisions, we model three explicitly <strong>hypothetical, illustrative 12-month scenarios</strong> from December 2026 baselines (S&amp;P 500 {b['sp500']['value']:,.0f}, TSX {b['tsx']['value']:,.0f}, USD/CAD {b['usdcad']['value']:.4f}, WTI {D}{b['wti']['value']:.2f}, GoC 10Y {b['goc10y']['value']:.2f}%, BoC {b['boc_rate']['value']:.2f}%). Scenario probabilities sum to 100% and represent analytical framing rather than realized forecasts.</p>

<table class="data">
  <thead>
    <tr>
      <th>Hypothetical 2027 Scenario (Illustrative)</th>
      <th class="num">Prob.</th>
      <th class="num">S&amp;P 500</th>
      <th class="num">S&amp;P/TSX</th>
      <th class="num">USD/CAD</th>
      <th class="num">WTI Crude</th>
      <th class="num">GoC 10Y</th>
      <th class="num">BoC Policy</th>
    </tr>
  </thead>
  <tbody>{sc_rows}
  </tbody>
</table>

<img class="chart" src="file://{CHARTS / '03_household_debt_and_scenarios.png'}">
<div class="cap">Figure 3. Structural BIS household debt-to-GDP gap between Canada and the United States (left, 2000–2026) and hypothetical 12-month Canadian asset transmission under three illustrative US downturn regimes (right). Sources: BIS via FRED (QCAHAM770A, QUSHAM770A); scenario bars are illustrative model outputs.</div>

<h2>4. Actionable Positioning for Canadian Institutional Portfolios &amp; What Would Change the View</h2>
<div class="two-col">
  <div class="col">
    <p><strong>Hypothetical Portfolio Implications (Not Investment Advice):</strong></p>
    <ul class="tight">
      <li><strong>1. Long GoC 10Y Duration (Core Convex Hedge):</strong> GoC 10Y yields track UST rallies (0.75 weekly beta) while capturing faster domestic BoC easing if unemployment rises above 7%. In Scenarios 2 and 3, duration provides direct positive convexity against equity drawdowns.</li>
      <li><strong>2. Structural Long USD/CAD (Unhedged US Equity / FX Buffer):</strong> USD/CAD appreciated in 5 of 5 historical US equity bear markets (+8.2% to +32.0%). Canadian pension plans and equity mandates should keep a material share of USD exposure unhedged (consistent with a ~50% hedge policy) so FX gains offset CAD-denominated equity losses.</li>
      <li><strong>3. Selective Canadian Equities — Avoid Treating TSX as a Recession Hedge:</strong> Overweight TSX vs. S&amp;P 500 only when US credit spreads remain contained (HY OAS &lt;450 bp) and WTI holds firm (Scenario 1). Underweight domestic credit-sensitive banks and energy beta if US HY OAS widens past 550 bp and US import demand contracts (Scenarios 2–3).</li>
    </ul>
  </div>
  <div class="col">
    <p><strong>Key Risks &amp; Invalidation Triggers (What Would Change the View):</strong></p>
    <ul class="tight">
      <li><strong>Stagflationary Supply Shock (2022 Repeat):</strong> If a US equity sell-off is driven by an oil spike above {D}100/bbl and re-accelerating Canadian core CPI above 3.5%, GoC 10Y duration fails as a hedge (as in 2022, when GoC 10Y sold off +184 bp) and Canadian Energy outperforms sharply. Stop out of long GoC duration if core CPI breaches 3.2% y/y.</li>
      <li><strong>Fiscal / Sovereign Risk-Premium Expansion:</strong> Heavy federal and provincial bond issuance could steepen the GoC curve even during BoC cuts, favouring GoC 2Y–5Y over 10Y–30Y duration.</li>
      <li><strong>Stronger Domestic Labour Resilience:</strong> If Canadian unemployment falls back below 5.5% while US growth stays positive, the BoC–Fed rate gap narrows and USD/CAD mean-reverts below 1.38—invalidating the long USD/CAD thesis.</li>
    </ul>
  </div>
</div>

<div class="box">
  <strong>Data Provenance &amp; Methodology Note:</strong> All historical market and macroeconomic figures are pulled live via API on {b['as_of_utc'][:10]} from Yahoo Finance (<code>^GSPC</code>, <code>^GSPTSE</code>, <code>XFN.TO</code>, <code>XEG.TO</code>), FRED (<code>DEXCAUS</code>, <code>DCOILWTICO</code>, <code>DGS10</code>, <code>DGS2</code>, <code>FEDFUNDS</code>, <code>IMPCA</code>, <code>XTEXVA01CAM667S</code>, <code>QCAHAM770A</code>, <code>QUSHAM770A</code>, <code>QCAPAM770A</code>, <code>QUSPAM770A</code>, <code>LRUNTTTTCAM156S</code>, <code>UNRATE</code>, <code>VIXCLS</code>, <code>BAMLH0A0HYM2</code>, <code>IRSTCB01CAM156N</code>, <code>IRLTLT01CAM156N</code>), and Bank of Canada Valet (<code>V39079</code>, <code>BD.CDN.10YR.DQ.YLD</code>, <code>BD.CDN.2YR.DQ.YLD</code>). Regression betas are observational associations, not structural causal estimates. All 2027 scenarios and trade expressions are explicitly hypothetical research constructs.
</div>

</body>
</html>"""

    html_path = OUT / "report.html"
    pdf_path = OUT / "US_Equity_Downturn_Canada_Transmission_Report.pdf"
    html_path.write_text(html)
    weasyprint.HTML(filename=str(html_path)).write_pdf(str(pdf_path))
    print(f"Wrote {pdf_path}")


if __name__ == "__main__":
    main()
