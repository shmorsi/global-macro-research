# Pre-registration — AI, productivity and the neutral rate

Written and committed **before** any analysis code was run on the data (see git history:
this file is the first commit). Results are reported in `outputs/results.json` and in the
note whether or not they support the hypotheses. Any deviation from this plan is logged at
the bottom of this file in a dated "Deviations" section.

## 1. Data vintage
All series are pulled programmatically on the build date (Dec 16 2026) from FRED (BLS, BEA,
CBO, Board of Governors, OECD series), the NY Fed (Holston-Laubach-Williams and
Laubach-Williams workbooks, final data point 2026Q3), Statistics Canada (tables 36-10-0206-01
and 36-10-0208-01) and the Bank of Canada Valet API. Raw files are cached in `data/raw/`.

## 2. Fixed assumptions (scenario inputs)
| Item | Value | Basis |
|---|---|---|
| AI boost to US annual TFP growth, 10-yr horizon — Low | 0.07 pp | Acemoglu (2024): "approximately a 0.07% increase in TFP growth annually" (upper bound) |
| — Central | 0.40 pp | BoC SAP 2026-20: "around 0.4 pps over the next 10 years in the United States"; inside OECD (2024) 0.25–0.6 pp |
| — High | 1.00 pp | Goldman Sachs (2023) ~1.5 pp labour-productivity boost ÷ capital multiplier 1.5 |
| Capital multiplier (labour productivity ÷ TFP) | 1.5 | OECD (2024) "standard capital multiplier of 1.5" |
| Canada AI TFP boost | 50% of the US boost in each scenario | Lower adoption/exposure assumption; tested against data in T3 |
| Mapping trend growth → r* | Δr* = c · Δg, c = 1.0 central; sensitivity c = 0.5 and c = 1.1 | HLW fix c = 1; LW-type estimate ≈1.1 reported in HLW (2023); c = 0.5 reflects the weak empirical link (see T4) |
| Labour input | unchanged by AI in all scenarios (Δg = Δ labour productivity) | Simplification; displacement effects ignored |
| Inflation target | 2% (Fed and BoC) | Official targets |
| Anchor for nominal neutral | BoC staff ranges (US 2.50–3.50%, Canada 2.25–3.25%), which already embed BoC's own AI assumption | BoC SAP 2026-21 |
| Term premium in 10-yr fair value | held at latest Kim-Wright estimate (FRED THREEFYTP10) | No view imposed on term premium in the mechanical table |

Scenario deltas to r* are measured **relative to the AI effect already embedded in the
official baseline** (US: 0.40 pp TFP per BoC SAP 2026-20; Canada: +0.2 pp potential growth per
BoC MPR April 2026 appendix), so the Central US scenario reproduces the official anchor by
construction and Low/High show the asymmetric risk around it.

## 3. Pre-registered tests (hypothesis, metric, pass rule)
- **T1 ICT analogy.** US private nonfarm business labour productivity growth (BLS) averaged
  over 1995–2004 exceeds 1988–1995 by > 1.0 pp, and TFP accounts for more than half of the
  acceleration. Pass if both hold.
- **T2 AI signal in the US so far.** Average annualised growth of US nonfarm business output per
  hour (FRED OPHNFB) from 2019Q4 to the latest quarter exceeds the 2004Q4–2019Q4 average by
  ≥ 0.5 pp. Pass/fail reported either way.
- **T3 Canada lag.** Canada business-sector labour productivity growth (StatCan 36-10-0206)
  from 2019Q4 to the latest quarter is below the US figure over the same window. Pass if lower.
- **T4 Productivity → real rates (time series).** OLS of the US real 10-yr yield (GS10 minus the
  LW inflation-expectations series) on trailing 40-quarter annualised labour-productivity growth,
  quarterly 1971Q1–2026Q3, Newey-West (8 lags). Hypothesis: slope > 0, p < 0.05. Stability check
  (reported, not a pass rule): same regression on 1971–1999 and 2000–2026.
- **T5 Did the last boom raise r*?** Change in the HLW one-sided US r* and trend growth g
  between 1995Q4 and 2004Q4. Hypothesis: both rise. Pass if both changes > 0.

## 4. Reporting rule
All five results go into the note's "Pre-registered results" box, including failures.

## Deviations (logged Dec 16 2026, after first run)
1. Added an illustrative Canada r* row with 50% pass-through from the US r* change, because
   the BoC treats the US neutral rate as its global proxy (SAP 2026-21). It is labelled
   illustrative and is not used for any pass/fail rule.
2. Added a robustness check to T4 (non-overlapping 20-quarter changes) after the
   pre-registered levels regression failed; reported alongside, not instead of, the failure.
3. Added descriptive charts (Canadian AI adoption from StatCan; underlying inflation) that
   carry no hypothesis.
4. T1 uses 1987–1995 as the pre-boom window (BLS contribution indices begin in 1987, so the
   first annual growth rate is 1988), matching the "1988–1995" wording above.

---
# Addendum v2: robotics, AI capex, prosperity (committed Dec 16 2026 before v2 analysis ran)

## New inputs
- IFR World Robotics 2026 (published Sep 24 2026) and the IFR robot-density release (Nov 12 2026). Values are entered by hand from the published documents into `data/manual/ifr_2026.csv`, with page or paragraph references.
- FRED: BEA contributions to real GDP growth from information-processing equipment (Y034RY2Q224SBEA) and software (B985RY2Q224SBEA); BLS IPE-intensity contribution (MPU4910163); nonfarm labour share (PRS85006173); electricity CPI (CUSR0000SEHF01); real median weekly earnings (LES1252881600Q); real GDP per capita (A939RX0Q048SBEA; World Bank NYGDPPCAPKD for USA/CAN); population 65+ share (SPPOP65UPTOZS*); US imports from China (IMPCH) and from the world (IMP0004); manufacturing construction spending (TLMFGCONS); electric-power industrial production (IPG2211S); manufacturing employment (MANEMP).

## New pre-registered tests
- **T6 Ageing drives automation (cross-country).** Spearman rank correlation between IFR 2025 manufacturing robot density and the 2025 share of population aged 65+ for every country with an IFR-published density value and a FRED 65+ series (expected: KOR, SGP, DEU, JPN, USA, CAN, CHN, MEX). Pass if rho > 0. With n ≈ 8, the p-value is reported but no significance is claimed.
- **T7 AI capex is now a macro-sized growth driver.** The mean contribution of information-processing equipment plus software to US real GDP growth (pp, annualised) over the latest four quarters exceeds its 2015–2019 mean. Pass if higher.
- **T8 Gains accrue to capital first.** The US nonfarm business labour share in the latest quarter is below 2019Q4. Pass if lower.
- **T9 Power is the AI bottleneck that shows up in prices.** US electricity CPI y/y in the latest month exceeds all-items CPI y/y. Pass if higher.
- **T10 Prosperity gap.** US real GDP per capita growth (World Bank constant USD), 2019–2025 annualised, exceeds Canada's. Pass if higher.

## Reporting rule
As before: all results go in the paper, pass or fail.
