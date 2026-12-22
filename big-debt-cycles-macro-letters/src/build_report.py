"""Build institutional WeasyPrint PDF for Big Debt Cycles & Global Macro Investment Letters."""
from __future__ import annotations

import base64
import json
from pathlib import Path
import weasyprint

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"


def ordinal(n: float) -> str:
    v = int(round(n))
    if 11 <= (v % 100) <= 13:
        return f"{v}th"
    return f"{v}{ {1: 'st', 2: 'nd', 3: 'rd'}.get(v % 10, 'th') }"


def b64(path: Path) -> str:
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def build_pdf() -> None:
    m = json.loads((OUT / "debt_cycle_metrics.json").read_text())
    lat, cr73, cr3 = m["latest"], m["credit_73y_baa"], m["credit_3y_ice"]
    c1 = b64(OUT / "charts" / "01_big_debt_cycles_g_minus_r.png")
    c2 = b64(OUT / "charts" / "02_credit_cycle_73y.png")

    era_rows = "".join(
        f"<tr><td><strong>{e['era']}</strong></td>"
        f"<td class='num'>{e['avg_fed_debt_gdp'] if e['avg_fed_debt_gdp'] is not None else '—'}%</td>"
        f"<td class='num'>{e['avg_us_priv_gdp'] if e['avg_us_priv_gdp'] is not None else '—'}%</td>"
        f"<td class='num'>{e['avg_ca_priv_gdp'] if e['avg_ca_priv_gdp'] is not None else '—'}%</td>"
        f"<td class='num'>{e['avg_nom_gdp_yoy']:.2f}%</td>"
        f"<td class='num'>{e['avg_us_10y']:.2f}%</td>"
        f"<td class='num'><strong>{e['avg_g_minus_r']:+.2f} pp</strong></td></tr>"
        for e in m["eras"]
    )

    html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<style>
@page {{ size: letter; margin: 0.5in 0.58in 0.55in 0.58in;
  @bottom-left {{ content: "Sherif Morsi | Big Debt Cycles (1950–2026) & Global Macro Investment Letters | Dec 2026"; font-size: 7.5pt; color: #5a6b7c; }}
  @bottom-right {{ content: counter(page); font-size: 7.5pt; color: #5a6b7c; }}
}}
body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; color: #162230; font-size: 9.2pt; line-height: 1.46; margin: 0; }}
.kicker {{ font-size: 7.5pt; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; color: #b4322a; margin-bottom: 4px; }}
h1 {{ font-size: 18.5pt; line-height: 1.15; color: #0f2744; margin: 0 0 6px; letter-spacing: -0.02em; }}
.meta {{ font-size: 8.2pt; color: #5a6b7c; margin-bottom: 12px; }}
.call-box {{ background: #0f2744; color: #f5f8fc; padding: 13px 16px; border-radius: 3px; margin-bottom: 14px; font-size: 9.0pt; line-height: 1.48; }}
.call-box strong {{ color: #ffffff; }}
h2 {{ font-size: 11.4pt; color: #0f2744; border-bottom: 1.5px solid #0f2744; padding-bottom: 3px; margin: 14px 0 8px; page-break-after: avoid; }}
h3 {{ font-size: 10.2pt; color: #245987; margin: 12px 0 5px; }}
table {{ width: 100%; border-collapse: collapse; margin: 8px 0 11px; font-size: 8.1pt; }}
th {{ background: #0f2744; color: #fff; text-align: left; padding: 5px 6px; font-weight: 600; }}
td {{ padding: 4.5px 6px; border-bottom: 1px solid #d9e1ea; vertical-align: top; }}
tr:nth-child(even) td {{ background: #f6f8fb; }}
.num {{ text-align: right; font-variant-numeric: tabular-nums; }}
.kpis {{ display: flex; gap: 10px; margin: 10px 0 12px; }}
.kpi {{ flex: 1; background: #f4f7fb; border-left: 3px solid #245987; padding: 7px 9px; }}
.kpi .v {{ font-size: 12.6pt; font-weight: 700; color: #0f2744; }}
.kpi .l {{ font-size: 7.2pt; color: #5a6b7c; text-transform: uppercase; letter-spacing: 0.04em; }}
img.chart {{ width: 100%; max-height: 2.35in; object-fit: contain; margin: 5px 0 3px; display: block; }}
.cap {{ font-size: 7.8pt; color: #5a6b7c; margin-bottom: 9px; }}
.pb {{ page-break-before: always; }}
.letter {{ border: 1px solid #cfd8e3; background: #fafbfd; padding: 11px 14px; border-radius: 3px; margin: 10px 0; }}
/* COMPACT_INSTITUTIONAL_LAYOUT */
@page {{ size: letter; margin: 0.42in 0.52in 0.46in 0.52in; }}
body {{ font-size: 8.85pt; line-height: 1.38; }}
h1 {{ font-size: 14.5pt; margin: 2px 0 4px; }}
.meta {{ margin-bottom: 6px; font-size: 8pt; }}
.call-box {{ padding: 6px 9px; margin: 6px 0 7px; font-size: 8.3pt; line-height: 1.32; }}
.kpis {{ gap: 6px; margin: 6px 0 8px; }}
.kpi {{ padding: 5px 6px; }}
.kpi .v {{ font-size: 12pt; }}
.kpi .l {{ font-size: 7pt; }}
h2 {{ font-size: 10.2pt; margin: 8px 0 4px; padding-bottom: 2px; }}
h3 {{ font-size: 9pt; margin: 5px 0 3px; }}
p, li {{ margin: 3px 0; }}
ul {{ margin: 3px 0 5px; padding-left: 16px; }}
table {{ margin: 5px 0 6px; font-size: 7.9pt; }}
th, td {{ padding: 3px 5px; }}
img.chart {{ width: 100%; max-height: 2.38in; object-fit: contain; margin: 4px 0 2px; display: block; }}
.cap {{ font-size: 7.4pt; margin: 1px 0 5px; }}
.letter {{ padding: 6px 9px; margin: 5px 0; break-inside: avoid; }}
.note {{ padding: 5px 8px; margin-top: 6px; font-size: 7.6pt; }}
</style></head><body>

<div class="kicker">GLOBAL MACRO &amp; CREDIT STRATEGY | LONG-TERM DEBT CYCLES &amp; INVESTMENT LETTERS</div>
<h1>Big Debt Cycles (1950–2026) &amp; Global Macro Investment Letters</h1>
<div class="meta">Sherif Morsi | Global Macro Research | 21 December 2026 | Live Data: FRED &amp; BIS Credit Series (1950–2026, {cr73['quarters']} quarterly Baa-10Y credit observations (1953–2026))</div>

<div class="call-box">
<strong>The call.</strong> Testing Ray Dalio's long-term debt-cycle framework across 75 years of US and Canadian data reveals a stark North American bifurcation. The United States has shifted from private-sector leverage to <strong>late-cycle sovereign fiscal dominance</strong> (Federal Debt at <strong>{lat['us_fed_debt_gdp']['value']:.1f}% of GDP</strong>, while nominal growth minus 10Y yield <em>g &minus; r</em> has compressed to <strong>{lat['g_minus_r']['value']:+.2f} pp</strong>—ending the post-2020 inflationary debt-erosion tailwind). Canada exhibits the opposite vulnerability: a massive <strong>private-sector credit overhang at {lat['ca_priv_credit_gdp']['value']:.1f}% of GDP</strong> (<strong>+{lat['ca_minus_us_priv_gap_pp']:.1f} pp</strong> above the US). Meanwhile, Moody's Baa–10Y corporate credit spread sits at <strong>{cr73['latest_bps']:.0f} bps</strong> (<strong>{ordinal(cr73['percentile'])} percentile</strong> of the 73-year 1953–2026 cycle; median {cr73['median_bps']:.0f} bps), while ICE BofA HY OAS stands at <strong>{cr3['hy_latest_bps']:.0f} bps</strong>. <strong>Macro stance:</strong> Steepeners in US rates (2s10s), structural long USD/CAD, and underweight US HY beta in favour of quality duration and convexity hedges.
</div>

<div class="kpis">
  <div class="kpi"><div class="v">{lat['us_fed_debt_gdp']['value']:.1f}%</div><div class="l">US Federal Debt / GDP</div></div>
  <div class="kpi"><div class="v">{lat['ca_priv_credit_gdp']['value']:.1f}%</div><div class="l">Canada Private Credit / GDP</div></div>
  <div class="kpi"><div class="v">{lat['us_priv_credit_gdp']['value']:.1f}%</div><div class="l">US Private Credit / GDP</div></div>
  <div class="kpi"><div class="v">{lat['g_minus_r']['value']:+.2f} pp</div><div class="l">US (g &minus; r) Spread</div></div>
  <div class="kpi"><div class="v">{cr73['latest_bps']:.0f} bp</div><div class="l">Baa−10Y ({ordinal(cr73['percentile'])} Pct, 73Y)</div></div>
</div>

<h2>Part I: Empirical Test of the Big Debt Cycle Framework (1950–2026)</h2>
<p>
Ray Dalio's <em>Principles for Navigating Big Debt Crises</em> distinguishes between <strong>deflationary deleveragings</strong> (where debt service exceeds income growth and real rates rise), <strong>inflationary deleveragings</strong> (where monetization erodes currency value), and <strong>beautiful deleveragings</strong> (where nominal GDP growth <em>g</em> modestly exceeds nominal borrowing costs <em>r</em> while credit-to-GDP stabilizes). Measuring <em>g &minus; r</em> (US nominal GDP YoY minus 10Y Treasury yield) alongside BIS private-credit and federal-debt ratios across five post-1970 regimes quantifies exactly where North America sits in December 2026.
</p>

<table>
<thead><tr><th>Debt-Cycle Regime</th><th class="num">US Fed Debt/GDP</th><th class="num">US Priv/GDP</th><th class="num">CA Priv/GDP</th><th class="num">Nom. GDP (g)</th><th class="num">US 10Y (r)</th><th class="num">Avg (g &minus; r)</th></tr></thead>
<tbody>{era_rows}</tbody>
</table>

<img class="chart" src="{c1}" alt="Big Debt Cycles and g-r" />
<div class="cap">Figure 1: US Federal Debt vs. US and Canadian Private Non-Financial Credit (% GDP, left) and US nominal GDP growth minus 10-year Treasury yield (right). Source: FRED &amp; BIS (1960–2026).</div>


<h2>Part II: 73-Year Corporate Credit Spread Cycle (1953–2026)</h2>
<p>
Extending credit-cycle testing across seven full decades (1953 Q2 to Q4 2026 (latest available through Dec 2026), {cr73['quarters']} quarters of Moody's Seasoned Baa minus 10Y Treasury yields) eliminates the short-window bias of 3-year OAS feeds. At <strong>{cr73['latest_bps']:.0f} bps</strong> (vs. 73-year median <strong>{cr73['median_bps']:.0f} bps</strong> and 90th-percentile recession level <strong>{cr73['p90_bps']:.0f} bps</strong>), corporate spreads sit in the <strong>{ordinal(cr73['percentile'])} percentile</strong> of post-1953 history, while ICE BofA HY OAS sits at <strong>{cr3['hy_latest_bps']:.0f} bps</strong> and IG OAS at <strong>{cr3['ig_latest_bps']:.0f} bps</strong>.
</p>

<img class="chart" src="{c2}" alt="30-Year Credit Spread Cycle" />
<div class="cap">Figure 2: Quarterly Moody's Seasoned Baa Corporate Bond Spread over 10-Year US Treasury (1953–2026). Source: FRED (BAA, GS10).</div>

<h2>Part III: Dated Global Macro Investment Letters (21 December 2026)</h2>

<div class="letter">
<h3>Macro Letter #1 (21 Dec 2026) — Fiscal Dominance Meets Priced-In AI r*: Position for US 2s10s Steepening</h3>
<p><strong>Thesis:</strong> US long-end Treasury yields (~4.98%) already price an optimistic AI neutral rate (~4.0% implied r*), while persistent federal deficits (debt at {lat['us_fed_debt_gdp']['value']:.1f}% of GDP) keep term premia structurally elevated. Meanwhile, any labour-market softening forces front-end rate cuts, creating asymmetric steepening convexity.</p>
<p><strong>Market pricing vs. disagreement:</strong> The market prices a flat curve because investors expect sticky front-end rates; we disagree on the 12-month horizon—fiscal supply anchors 10Y+ yields even if the Fed eases 50–75 bps on cyclical cooling.</p>
<p><strong>Hypothetical trade &amp; sizing:</strong> DV01-neutral <strong>US 2s10s steepener</strong> (2.0% risk budget, target +45 bps steepening). <strong>Downside / Invalidation:</strong> Core PCE re-accelerating &gt;3.5% forcing renewed Fed hikes (bear flattening); stop out if 2s10s breaks -15 bps.</p>
</div>

<div class="letter">
<h3>Macro Letter #2 (21 Dec 2026) — Asymmetric Credit Risk &amp; Canada's Private-Debt Overhang</h3>
<p><strong>Thesis:</strong> Canada's private non-financial credit-to-GDP ({lat['ca_priv_credit_gdp']['value']:.1f}%) exceeds the US ({lat['us_priv_credit_gdp']['value']:.1f}%) by <strong>+{lat['ca_minus_us_priv_gap_pp']:.1f} pp</strong>, making Canadian domestic demand structurally more rate-sensitive and capping Bank of Canada terminal rates below the Fed. Concurrently, 73-year Baa–10Y spreads at {cr73['latest_bps']:.0f} bps ({ordinal(cr73['percentile'])} historical percentile; ICE BofA HY OAS {cr3['hy_latest_bps']:.0f} bps) leave tight compensation against refinancing stress.</p>
<p><strong>Market pricing vs. disagreement:</strong> Credit markets price a permanent soft landing; we view risk/reward in generic HY beta as negatively skewed with 150–250 bps of widening risk vs. &lt;40 bps of tightening upside.</p>
<p><strong>Hypothetical trade &amp; sizing:</strong> <strong>Underweight US HY credit beta</strong> vs. sovereign quality (1.0% risk budget via CDX HY protection / quality rotation) paired with <strong>structural Long USD/CAD</strong> (1.0% risk budget). <strong>Downside / Invalidation:</strong> Carry bleed if HY stays pinned &lt;325 bps for 12+ months; exit USD/CAD if Canadian labour productivity rebounds &gt;1.5% y/y for two quarters and BoC–Fed 2Y spread narrows inside -75 bps.</p>
</div>

<h2>Part IV: Consolidated Positioning &amp; Risk-Budget Summary</h2>
<table>
<thead><tr><th>Trade Expression</th><th>Source Letter</th><th class="num">Risk Budget</th><th>Target / Horizon</th><th>Hard Invalidation / Stop</th></tr></thead>
<tbody>
<tr><td><strong>US 2s10s Curve Steepener (DV01-Neutral)</strong></td><td>Macro Letter #1</td><td class="num">2.0%</td><td>+45 bps steepening (12m)</td><td>Core PCE &gt;3.5% with Fed hikes; 2s10s &lt;&minus;15 bps</td></tr>
<tr><td><strong>Underweight US HY Credit Beta vs. Quality</strong></td><td>Macro Letter #2</td><td class="num">1.0%</td><td>+150–250 bps widening skew</td><td>HY OAS pinned &lt;325 bps for 12+ months (carry stop)</td></tr>
<tr><td><strong>Structural Long USD/CAD</strong></td><td>Macro Letter #2</td><td class="num">1.0%</td><td>Canada private-debt drag</td><td>Canada LP &gt;1.5% y/y (2Q) &amp; BoC–Fed 2Y inside &minus;75 bps</td></tr>
</tbody>
</table>
<div class="note" style="background:#f5f7fa;border-left:3px solid #b88324;padding:6px 9px;margin-top:7px;font-size:7.9pt;color:#334155;">
<strong>Data and methodology note:</strong> Quarterly US Federal Debt/GDP (<code>GFDEGDQ188S</code>), BIS Private Non-Financial Credit/GDP (<code>QUSPAM770A</code>, <code>QCAPAM770A</code>), nominal GDP (<code>GDP</code>), 10Y Treasury (<code>GS10</code>), Moody's Baa yield (<code>BAA</code>), and ICE BofA OAS series (<code>BAMLH0A0HYM2</code>, <code>BAMLC0A0CM</code>) are pulled from FRED through Q4 2026 (latest available Dec 2026). Hypothetical trade expressions are illustrative macro research views, not realized portfolio performance.
</div>
</body></html>"""

    pdf_path = OUT / "Big_Debt_Cycles_and_Macro_Letters.pdf"
    weasyprint.HTML(string=html).write_pdf(str(pdf_path))
    print(f"Built PDF: {pdf_path} ({pdf_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    build_pdf()
