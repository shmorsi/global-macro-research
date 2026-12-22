# Resume: Projects entry (one entry, pick ONE bullet set per resume)

**Title line**
**AI & Robotics Productivity Boom: Neutral Rate (r\*), Rates & Cross-Asset Strategy** | Python, FRED API, Econometrics | Dec 2026

## Variant A: FINANCE (macro, rates, strategy, pension funds)
- Authored a 12-page macro research paper on the AI and robotics productivity boom. It estimates a 3.0% central US neutral rate against a market-implied ~4.0% (10-year 4.86% less a 0.85% term premium), and argues the long end already prices the bull case.
- Translated growth accounting and Laubach-Williams r* scenarios (US 10-year fair value 3.35–4.75%) into 4 cross-asset trades with targets and invalidation levels: a 2s10s steepener, a UST–GoC spread tightener from 130 bp, long USD/CAD, and AI-infrastructure equities vs bonds.
- Quantified the AI capex and robotics drivers: tech capex was 1.02 pp of US GDP growth (44%), 603,307 robots were installed globally in 2025 (59% in China), and Canada's GDP per capita fell from 73.9% to 66.8% of the US level. Linked these to Canadian bank margins and credit.

## Variant B: AI / SOFTWARE (tech, data science, quant dev)
- Built a reproducible Python pipeline (pandas, statsmodels, SciPy) that pulls 41 FRED API series plus NY Fed, Statistics Canada and Bank of Canada data to measure the macro impact of AI and robotics. It writes a single results file that renders a 12-page PDF with 13 charts.
- Wrote an independent QA script that re-derives every headline number from raw data and checks literature quotes against source PDF pages. All 147 checks pass, and all work is version-controlled in Git.
- Showed that AI capex (IT equipment plus software) contributed 1.02 pp of US real GDP growth over the last 4 quarters, more than triple the 2015–19 average, and connected it to a higher neutral rate and AI-infrastructure investing.

## Variant C: DATA (econometrics, research, central-bank RA)
- Pre-registered 10 hypotheses in Git before analysis, then tested them with growth accounting, OLS with Newey-West errors and Spearman correlation. 9 pass, and the core productivity-to-real-yield test fails (slope −0.84, p = 0.16); both results are reported.
- Decomposed US productivity growth (2.25%/yr since 2019 vs 1.54% in 2004–19) into capital deepening, labour composition and TFP (0.59% → 1.09%), and benchmarked it against Canada (0.39%/yr) and the 1990s ICT boom.
- Combined IFR robot data (density US 323 vs Canada 242) with 41 FRED series to model r* scenarios, showing US neutral in a 2.5–3.9% range vs a market-implied ~4.0%.

## Keywords covered
macro, global macro, rates, neutral rate, r*, term premium, yield curve, FX, cross-asset, asset allocation, productivity, TFP, growth accounting, AI capex, robotics, automation, data centres, geopolitics, central banks, Federal Reserve, Bank of Canada, FRED, Python, pandas, statsmodels, econometrics, regression, Newey-West, Git, reproducible research

## Traceability (every resume number → paper)
| Number | Where in the paper |
|---|---|
| 12 pages, 13 charts | PDF |
| 3.0% central neutral; ~4.0% implied; 4.86%; 0.85% | p. 1 call; §1; §7 |
| 3.35–4.75% fair value; 2.5–3.9% neutral | §7 scenario table |
| 130 bp spread; 4 trades | p. 1 trade table |
| 1.02 pp, 44%, triple 2015–19 (0.30) | p. 1 key findings; §3 |
| 603,307 robots; 59% China | §3 (IFR Exec Summary p. 4; press p. 14) |
| 73.9% → 66.8% | §10 |
| 2.25% vs 1.54%; 0.39%; TFP 0.59 → 1.09 | §2, §4 |
| 10 tests, 9 pass, T4 slope −0.84, p = 0.16 | §6 box; §12 scorecard |
| Density 323 vs 242 | §3 Figure 2 |
| 41 FRED series | §13; repo `data/raw/manifest.json` |
| 147 QA checks | QA.md; `repo/outputs/qa_results.txt` |
