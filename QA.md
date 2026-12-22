# QA — self-review of the flagship paper (16 Dec 2026)

Paper: `AI_Robotics_Productivity_Neutral_Rate.pdf` (12 pages: a 1-page executive summary, 10 pages of analysis and references, and 1 page of disclosures).

## 1. Numbers vs sources (automated)
`repo/src/qa_check.py` (run with the local literature folder) checks four things:
- **Independent v1 recomputation from raw files, without analysis.py.** Covers US and Canada productivity growth 2019Q4–2026Q3, US TFP 2004–19 and 2019–25, HLW r* for both countries, the UST 10-yr and the UST–GoC spread. 8 numbers, 16 checks.
- **Independent v2 recomputation, without robotics.py:**
  - tech-capex contribution to GDP (last 4 quarters and 2015–19)
  - electricity CPI vs all-items CPI, and the 2015–19 electricity average
  - labour share (2019Q4 and latest)
  - GDP per capita growth and the Canada/US ratio (2019 and 2025)
  - China's share of US imports (peak and latest)
  - manufacturing construction (level and multiple)
  - the T6 Spearman rho

  That is 16 numbers, each checked against the paper's rounding and confirmed present in the PDF.
- **Strings in the PDF.** Every headline figure from results.json appears in the PDF text: 39 v1 strings and 22 v2 strings, including the IFR figures, hyperscaler capex and the RBC cross-references.
- **Literature quotes on the cited PDF page:**
  - 16 checks on Acemoglu, OECD, Goldman Sachs, Brynjolfsson et al. and HLW
  - 11 on the IFR Executive Summary pp. 4–5 and press presentation pp. 14, 15, 17, 32, 33
  - 6 on the IFR density release
  - 5 on the BoC SAP text

**Result: 147/147 checks passed** (`repo/outputs/qa_results.txt`).

## 2. Manual checks (v2)
| Check | Result |
|---|---|
| 44% of GDP growth = 1.02 / 2.30 | 44.3%, correct |
| "More than three times" the 2015–19 tech contribution (1.02 / 0.30) | 3.4x, correct |
| US density 33.5% above Canada (323/242) | 1.335, correct |
| China installs 9.2x US (354,226 / 38,428) | 9.22, correct |
| "TFP growth has nearly doubled" (0.59 → 1.09) | 1.85x; wording changed from "roughly doubled" to "nearly doubled" |
| "Half the acceleration of the ICT boom" (+0.50 vs +1.03 pp) | Correct |
| Manufacturing construction 2.18x the 2015–19 average (168.6 / 77.4) | Correct; the paper also states it is down from the $250.2bn peak |
| T9 "pass by a hair" (3.74 vs 3.73) | Reported as economically a tie |
| T6 PASS by rule (rho > 0), but p = 0.23 with n = 8 | Reported as weak and not significant |
| "US is the second-largest market, ahead of Japan" (38,428 vs 36.2k) | Correct. Originally "overtook", softened to a statement of the 2025 ranking |
| IFR "reshoring policy" quote | Exact slide title on press PDF p. 17: "US: Reshoring policy drives robot demand" |
| Humanoids "nearly 7,000"; ">50% of 174 makers in China" | Exact wording on press PDF pp. 32–33 |
| RBC cross-references (C$399mm / −C$568mm, C$111.8bn, C$0.76, CET1 13.3%) | Match the companion RBC report's talk track |
| Hyperscaler capex | Secondary compilation; flagged in text and disclosures (definitions differ) |
| Tariff claim | An unverified attribution to the BoC MPR was removed; now worded generically |
| Trade targets (60 bp, 80 bp) | Labelled as judgement, anchored on the 1990–2019 median of 117 bp and the r*-justified gap of 15–60 bp |
| Single-stock calls | None. Sector themes only, because no valuation evidence was gathered (stated in disclosures) |
| Growth-accounting identity | Residual 0.00 in all 8 rows (unchanged from v1) |
| Spread 130 vs 131 | robotics.py now reads the same market value as analysis.py (130 bp) |

## 3. Layout (visual)
Every page was rendered to PNG and inspected after the final build.
- **Page 1:** title, call box, trade table with invalidation levels and 5 key findings fit on one page. A desk head can read it in about 2 minutes.
- **Figures:** 13 figures, none split across pages, each with a source line.
- **Fixes during review:**
  - the Fig. 2 density labels were clipped by the right panel (fixed by widening the axis and moving the world-average label into a legend)
  - the Fig. 11 and Fig. 12 date axes were crowded (now 2- and 4-year ticks)
  - a Python quote-escaping error in the Fig. 11 caption
  - the footer still showed the v1 title
- **Remaining cosmetic issues:**
  - p. 6 is about 45% white space, because the scenario table is kept whole on p. 7
  - p. 11 (methods and references) is about one-third full
  - the source line on Fig. 10 sits close to its tick labels
  - legend fonts on Fig. 9 are small but legible

## 4. Honest limitations (all stated in the paper)
- **T4 fails.** The core productivity-to-real-yield link is not robust in US data.
- **Thin results.** T5 and T9 pass but are economically thin. T6 is not statistically significant.
- **HLW puts US r* (1.09%) below Canada's (1.81%).** This contradicts the narrative and is shown in §6.
- **Attribution is unproven.** The US productivity break began in 2020, before generative AI.
- **Judgement.** Scenario probabilities and trade targets are judgement.
- **Unverified sources.**
  - BoC SAPs, StatCan, IMF and David (1990) are cited by section, not page.
  - Hyperscaler capex comes from a secondary source (EDGAR was blocked).
- **Data vintage.**
  - Canada growth accounting ends in 2023.
  - IFR density covers only 8 economies here, so n = 8 for T6.
