# SOURCES — every figure in the flagship paper, traced

Paper: *Robots, Compute and r\*: The AI–Robotics Productivity Boom Is Real, American, and Already Priced at the Long End* (16 Dec 2026). Sections A–C cover the core macro figures; section D covers the v2 robotics, AI-capex, power, prosperity, geopolitics and investing figures. Page numbers are PDF pages.

Page convention: "PDF p. N" is the Nth page of the PDF file as downloaded (pdftotext page split),
which can differ from the printed folio. Files marked *(text only)* were blocked to direct download;
their text was read via a web fetch, so they are cited by section or table, not by page.

## A. Computed from data (reproduced by `repo/src/analysis.py` → `repo/outputs/results.json`)
| Figure in note | Value | Series / table | Pulled |
|---|---|---|---|
| US nonfarm output per hour growth, 2019Q4–2026Q3 | 2.25% a year | FRED OPHNFB (BLS), quarterly to 2026Q3 | Dec 16 2026 |
| Same, 2004Q4–2019Q4 | 1.54% a year | FRED OPHNFB | " |
| US LP index 2026Q3 (2019Q4=100) / y/y | 116.4 / 2.39% | FRED OPHNFB | " |
| US LP 1995Q4–2004Q4 vs 1973Q4–1995Q4 | 3.07% vs 1.49% | FRED OPHNFB | " |
| Canada business-sector LP, 2019Q4–2026Q3 | 0.39% a year; index 102.7; y/y 0.08% | StatCan 36-10-0206-01 | " |
| Canada LP 2004Q4–2019Q4 | 0.84% a year | StatCan 36-10-0206-01 | " |
| US growth accounting (LP / capital intensity / labour comp. / TFP) 1987–95, 1995–2004, 2004–19, 2019–25 | 1.54/0.68/0.38/0.47; 3.07/1.30/0.26/1.50; 1.56/0.68/0.29/0.59; 2.29/0.88/0.32/1.09 | FRED MPU4910062, MPU4910152, MPU4910182, MFPNFBS (BLS, annual to 2025) | " |
| Canada growth accounting, same periods to 2023 | 1.18/0.89/0.45/−0.17; 1.95/0.93/0.32/0.70; 0.85/0.78/0.25/−0.18; 0.29/0.28/0.29/−0.28 | StatCan 36-10-0208-01, business sector (latest year 2023) | " |
| Canada ICT capital input growth 1995–2004 / 2004–19 | 13.18% / 4.24% | StatCan 36-10-0208-01 | " |
| US TFP growth 1948–73, 1973–95, 1995–2004, 2004–19, 2019–25 | 1.86, 0.30, 1.50, 0.59, 1.09 | FRED MFPNFBS | " |
| HLW 2026Q3: US g / z / r*; Canada g / z / r* | 2.56 / −1.69 / 1.09; 1.96 / −0.42 / 1.81 | NY Fed HLW current-estimates workbook (final data point 2026Q3) | " |
| HLW US r* & g, 1995Q4 → 2004Q4 | 2.59 → 2.63; 2.66 → 2.74 | same | " |
| Corr. of 4-qtr changes, US vs Canada HLW r*, since 1990 | 0.61 | same | " |
| T4 regression | full slope −0.84 (s.e. 0.60, p 0.16, n 223); 1971–99 −2.69; 2000–26 +1.44; 5-yr changes −0.28 (p 0.68, n 11) | FRED GS10, OPHNFB; NY Fed LW "input data" inflation expectations | " |
| UST 10y / 2y | 4.86% / 4.72% (Dec 14 2026) | FRED DGS10, DGS2 | " |
| GoC 10y / 2y | 3.56% / 3.13% (Dec 15 2026) | BoC Valet BD.CDN.10YR.DQ.YLD, BD.CDN.2YR.DQ.YLD | " |
| UST–GoC 10y spread; percentile since 2000; 2010–19 avg | 130 bp; 99th; 32 bp | computed from the two above | " |
| Kim-Wright 10y term premium | 0.85% (Dec 11 2026) | FRED THREEFYTP10 | " |
| 10y TIPS | 2.78% (Dec 14 2026) | FRED DFII10 (in results.json; not quoted in the note) | " |
| Effective fed funds | 3.63% (Aug 2026) → 3.75% (Sep) → 3.88% (Oct, Nov) | FRED FEDFUNDS (monthly avg) | " |
| FOMC longer-run median | 3.0 (Dec 10 2025) → 3.1 (Mar 18 2026) → 3.2 (Sep 16 2026) → 3.4 (Dec 9 2026) | FRED FEDTARMDLR | " |
| BoC target rate | 2.25% → 2.50% (Oct 29 2026) → 2.75% (Dec 10 2026) | BoC Valet V39079 | " |
| US core PCE y/y; CPI y/y | 3.26% (Oct 2026); 3.73% (Nov 2026) | FRED PCEPILFE, CPIAUCSL | " |
| Canada CPI y/y; CPI-trim; CPI-median | 2.36%; 1.7%; 2.0% (Nov 2026) | BoC Valet STATIC_INFLATIONCALC, CPI_TRIM, CPI_MEDIAN | " |
| USDCAD | 1.419 (Nov 2026 monthly avg) | FRED EXCAUS | " |
| Scenario table | see repo/outputs/scenarios.csv | model in analysis.py §8 | " |

## B. Published figures quoted
| Claim in note | Source | Location | Verified how |
|---|---|---|---|
| AI raises TFP "no more than 0.71%" over 10 years, "approximately a 0.07% increase in TFP growth annually" | Acemoglu (2024), "The Simple Macroeconomics of AI", MIT version (Apr 2024) | PDF p. 5 (also abstract p. 1, p. 30, p. 44) | pdftotext grep of lit/acemoglu2024.pdf |
| With hard tasks, TFP gains "less than 0.55%" | same | PDF p. 1 (abstract), p. 6, p. 44 | same |
| GDP "around 1.1% over the next 10 years" | same | PDF p. 5 | same |
| AI adds 0.25–0.6 pp to annual TFP growth, 0.4–0.9 pp to labour productivity; capital multiplier 1.5 | Filippucci, Gal & Schief (2024), OECD AI Papers No. 29 | PDF p. 4 (abstract), p. 11 | lit/oecd_miracle.pdf |
| ICT added up to 1–1.5 pp to US TFP 1995–2004 (citing Byrne et al. 2013; Bunel et al. 2024) | same | PDF p. 11 (fn 13) | same |
| Baumol drag ~0.1 pp a year; "nearly a third" with stronger dispersion | same | PDF p. 11; abstract page via OECD site | web-search extract of the PDF and OECD page |
| AI raises US labour productivity growth "just under 1½pp" over 10 years | Hatzius, Briggs, Kodnani & Pierdomenico (2023), Goldman Sachs | PDF p. 1 | lit/gs2023.pdf |
| Electric motor and PC: LP growth rose ~1.5 pp a year in the 10 years after the boom started; booms began around half-of-businesses adoption | same | PDF p. 13 | same |
| Range 0.3–3.0 pp | same | PDF p. 14 | same |
| Global GDP +7% | same | PDF p. 15 | same |
| Generative-AI assistant raises issues resolved per hour 15% on average; ~30% for less-skilled/less-experienced workers; 5,172 agents | Brynjolfsson, Li & Raymond, arXiv:2304.11771v2 (Nov 2024) | PDF p. 1 (abstract), p. 3 | lit/bry_arxiv.pdf. NB: the earlier NBER WP 31161 abstract reported 14% / 34%; the note uses the later v2 figures |
| HLW fix c = 1 on trend growth in the r* equation | Holston, Laubach & Williams (2023), FRBNY SR 1063 | PDF p. 43 | lit/hlw2023.pdf |
| LW-type estimate of c ≈ 1.097–1.128 | same | PDF p. 54, Table A2 (c = 1.097 LW, 1.128 HLW-sample; final-obs. r* s.e. 1.57–1.68 pp) | same |
| US neutral 2.50–3.50% (was 2.25–3.25%); Canada 2.25–3.25% unchanged; revision "supported by investment in artificial intelligence (AI) and its broader adoption"; US neutral as global proxy; labour-share AI channel; ranges narrower than econometric models suggest | Alves et al. (2026), BoC SAP 2026-21 | Overview; Table 1; "Stronger outlook…" section; Canadian neutral rate section; Risks; Conclusion *(text only)* | lit/boc_sap2026_21.txt |
| US potential growth 2.3% (2026), 2.4% (2027–29); AI ~0.4 pp annual TFP over 10 years in US; 0.2 pp euro area; "major US tech firms … invest heavily in AI capacity in 2026–27" | de Munnik et al. (2026), BoC SAP 2026-20 | Table 1; US section; euro-area section *(text only)* | lit/boc_sap2026_20.txt |
| Canada potential growth 1.2% (2026), 1.3% (2027), 1.5% (2028); trend LP ~1.4%; AI +0.2 pp to potential growth | BoC MPR April 2026, Appendix | Table A-1, Table A-2 and text *(text only)* | web fetch of bankofcanada.ca appendix |
| Canada potential averages 1.5% over 2027–29 | Chernoff et al. (2026), BoC SAP 2026-19 | Abstract *(text only)* | web-search extract of the PDF |
| Canada AI use 6.1% (2024Q2), 12.2% (2025Q2), 19.2% (2026Q2); by industry 42.3% / 40.4% / 32.4% | StatCan 11-621-M2025008 and 11-621-M2026010 (CSBC) | Text and Table 1 *(text only)* | web-search extracts of statcan.gc.ca pages |
| ~40% of global employment exposed to AI; ~60% in advanced economies | Georgieva (2024), IMF Blog, summarising IMF SDN 2024/001 | Blog text *(text only)* | web fetch of imf.org blog |
| Dynamo took decades; gains came from factory redesign | David (1990), AER P&P 80(2): 355–361 | Qualitative only; **not page-verified** (JSTOR blocked) | — |

## D. v2 additions (robotics, AI capex, power, prosperity, geopolitics, investing)

### D1. Computed from data (`repo/src/robotics.py` → `results.json["v2"]`; re-derived independently in `src/qa_check.py`)
| Figure in paper | Value | Source series | Method |
|---|---|---|---|
| IT equipment + software contribution to US real GDP growth, last 4 quarters to 2026Q3 | 1.02 pp (IPE 0.65, software 0.37) | BEA via FRED `Y034RY2Q224SBEA`, `B985RY2Q224SBEA` | mean of the 4 latest quarterly annualised contributions |
| Same, 2015–19 average | 0.30 pp | same | mean of quarterly contributions 2015Q1–2019Q4 |
| Share of real GDP growth | 44% of 2.30% | `GDPC1` | 1.02 ÷ mean annualised q/q growth over the same 4 quarters |
| IPE-intensity contribution to US labour productivity | 0.2 pp (2025) | BLS via FRED `MPU4910163` | as published |
| US electricity CPI y/y vs all-items CPI | 3.74% vs 3.73% (Nov 2026); 2015–19 avg 0.52% | BLS via FRED `CUSR0000SEHF01`, `CPIAUCSL` | 12-month % change |
| Electric-power industrial production | +0.32% y/y | Fed via FRED `IPG2211S` | 12-month % change |
| US nonfarm labour share (2017 = 100) | 99.6 (2019Q4) → 93.3 (2026Q3) | BLS via FRED `PRS85006173` | levels |
| Real median weekly earnings | +0.32% a year since 2019Q4 | BLS via FRED `LES1252881600Q` | annualised log change |
| Canada business-sector labour share index | 102.4 (2019Q4) → 100.0 (latest) | StatCan 36-10-0206-01 | levels |
| Real GDP per capita growth 2019–25 | US 1.78%/yr, Canada 0.12%/yr; Canada 73.9% → 66.8% of US | World Bank via FRED `NYGDPPCAPKDUSA`, `NYGDPPCAPKDCAN` (constant 2015 US$) | annualised log change; level ratio |
| China's share of US goods imports (12-month sums) | peak 21.8% (Feb 2016) → 7.8% (Oct 2026) | Census via FRED `IMPCH`, `IMP0004` | 12m sum ratio |
| US manufacturing construction spending | $168.6bn SAAR (Oct 2026) = 2.18× 2015–19 average ($77.4bn); peak $250.2bn (Sep 2024) | Census via FRED `TLMFGCONS` | levels |
| US manufacturing employment | 12,760k (Dec 2019) vs 12,697k (Nov 2026) | BLS via FRED `MANEMP` | levels |
| Population aged 65+ (2025) | KOR 20.3, SGP 14.2, DEU 23.7, JPN 30.0, USA 18.4, CAN 20.3, CHN 14.9, MEX 8.5 | World Bank via FRED `SPPOP65UPTOZS{ISO3}` | latest value |
| T6 ageing vs robot density | Spearman rho 0.48, p 0.23 (Pearson 0.24, p 0.56), n = 8 | IFR density + above | `scipy.stats.spearmanr` |
| US density vs Canada; China installs vs US | +33.5%; 9.2× | IFR figures below | 323/242 − 1; 354,226/38,428 |
| Trade anchors: US 2s10s now 14 bp, median 117 bp (1990–2019), 99 bp (since 2000); UST–GoC 10y spread 130 bp, post-2000 median 23 bp, max 158 bp (3 Feb 2025); USD/CAD 1.419 (Nov 2026) vs 1.305 (2015–19 avg) | — | FRED `DGS10`, `DGS2`, `EXCAUS`; BoC Valet `BD.CDN.10YR.DQ.YLD` | daily/monthly levels; targets of 60 bp and 80 bp are the author's judgement anchored on these |

### D2. Published figures quoted
| Claim in paper | Source | Location | Verified how |
|---|---|---|---|
| Record 603,307 installations in 2025 (+11%); operational stock 5,079,078; China 354,226; forecasts 655,000 (2026) and 806,000 (2029) | IFR, *World Robotics 2026 – Executive Summary Industrial Robots* | PDF p. 4 | pdftotext of lit/ifr_exec_2026.pdf (qa_check) |
| US 38,428 installations (+12%), 67% of the Americas | same | PDF p. 5 | same |
| China 59% of global installations; top-10 market growth rates (US +12%, China +20%, Japan −19%, Korea −1%, Germany −8%, Mexico −7%, Singapore +26%) | IFR, *World Robotics 2026* press-conference presentation, 24 Sep 2026 | PDF p. 14 | pdftotext of lit/ifr_press_2026.pdf |
| Chinese suppliers' share of China's market 55% | same | PDF p. 15 | same |
| "US: Reshoring policy drives robot demand" | same | PDF p. 17 | same |
| Nearly 7,000 humanoid robots sold in 2025 | same | PDF p. 32 | same |
| 174 humanoid manufacturers identified, more than half in China | same | PDF p. 33 | same |
| Robot density 2025: Korea 1,066; Singapore 873; Germany 469; Japan 452; US 323; Canada 242; China 193; Mexico 64; global average 152; China +147% 2020–25 | IFR press release "Robot Density Highest in South Korea, Singapore and Germany", 12 Nov 2026 (ifr.org) | web page, single page | text saved to lit/ifr_density_2026.txt (qa_check) |
| Hyperscaler 2026 capex guidance: Microsoft ~$170bn, Alphabet $195–205bn, Meta $135–145bn, Amazon ~$220bn (≈$730bn midpoint total); Q3 2026 capex $208.8bn (AMZN 77.3, GOOGL 51.4, MSFT 45.2, META 34.9) | GridTilt (30 Oct 2026) and Vantage compilations of Q3 2026 company earnings releases | web articles *(secondary source; company definitions differ — flagged in the paper)* | web fetch; company 10-Q/EDGAR access was blocked (HTTP 403), so not checked against filings |
| RBC: ±100 bp shock moves 12-month NII +C$399mm / −C$568mm (~1%); 2029 renewal peak C$111.8bn; C$0.76 EPS per +1 pp unemployment; CET1 13.3% | Author's companion RBC initiation report (Dec 2026), itself sourced from RBC FY2026 filings | Companion RBC initiation report (`rbc-equity-research-report`) | Cross-checked against RBC FY2026 filings and model outputs |

## C. Could not source / not used
- IMF SDN 2024/001 PDF (imf.org blocked direct download): cited through the IMF Managing Director's blog that summarises it; no page refs.
- David (1990): full text not retrieved; cited qualitatively only, no numbers attributed.
- US Census BTOS AI-use rate: official file not retrieved (only third-party mirrors), and it uses a 2-week reference period, so it is not comparable with StatCan's 12-month measure. Excluded.
- Hamilton, Harris, Hatzius & West (2016) on the weak r*–growth link: PDF not retrievable; not cited. Our own T4 test makes the same point with our data.
- Hyperscaler 10-Q filings (SEC EDGAR returned HTTP 403): capex figures taken from a secondary compilation and flagged as such.
- No sector valuation data were gathered, so the investing section names sector themes only, with no single-stock calls.
- Bank of Canada PDFs (sap2026-19/20/21) blocked direct download (HTTP 403): text read via web fetch, so they are cited by section or table, not page.
