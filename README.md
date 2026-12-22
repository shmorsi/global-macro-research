# Robots, Compute and r*: The AI–Robotics Productivity Boom Is Real, American, and Already Priced at the Long End

*Flagship global macro & rates research paper examining how AI capex and industrial robotics reshape productivity, potential GDP, the neutral rate (r*), sovereign curves, FX, and US–Canada–China geopolitics.*

## Investment Conviction Summary

- **Investment question:** Is the AI and robotics investment wave lifting trend productivity and the neutral rate (r*), and how much of that regime shift is already priced into long-end US and Canadian yields?
- **Stated view:** The productivity boom is real and overwhelmingly American (US output per hour up **2.25%/yr** since 2019; TFP growth nearly doubled from **0.59%** to **1.09%/yr**), justifying a higher nominal US neutral rate near **3.0–3.4%**. However, at **4.86%** (14 Dec 2026), the 10-year US Treasury already implies r* near **4.0%** (net of a **0.85%** Kim–Wright term premium)—close to the high-AI scenario (**3.9%**) and above the central case (**3.0%**). Canada misses the boom (**0.39%/yr** productivity since 2019) while importing the higher global cost of capital.
- **Evidence:** Pre-registered growth accounting, Holston–Laubach–Williams r* decomposition, and robotics/power/geopolitics analysis across **41 FRED series**, NY Fed HLW/LW estimates, Statistics Canada, Bank of Canada Valet, and IFR World Robotics data (**147/147** automated QA checks passed; **9 of 10** pre-registered tests pass by rule, with honest reporting of the 1 decisive failure—productivity-to-real-yield regression slope -0.84, p = 0.16).
- **Key risks:** Core PCE re-accelerating above 3.5% (bear-flattening the curve), hyperscaler capex guidance cuts (~US$730bn 2026 combined capex), or an electricity/grid bottleneck stalling deployment (US electricity CPI at 3.74% y/y vs 0.52% in 2015–19).
- **What would change the view (invalidation):** US productivity sustaining >3.0% y/y for four consecutive quarters (justifying >4% r*) or rolling over below 1.5% y/y alongside hyperscaler capex cuts (favouring long duration).

## Positioning Summary (12–18 Month Horizon)

| Trade Expression | Level (Dec 2026) | Target | Rationale | Invalidation |
|---|---|---|---|---|
| **US 2s10s steepener** | 14 bp | 60 bp | Higher r* and term premium at long end; front end anchored by cycle (1990–2019 median 117 bp) | Core PCE > 3.5% with Fed hikes; curve < -10 bp |
| **UST–GoC 10Y spread tightener** | 130 bp | 80 bp | 99th percentile since 2000; r* differential justifies 15–60 bp | US productivity > 3% y/y for 4Q; spread > 160 bp |
| **Long USD/CAD (structural)** | 1.419 | Hold | 1.86 pp/yr productivity gap; Canada GDP/capita fell from 73.9% to 66.8% of US | Canada productivity > 1.5% y/y for 2Q |
| **AI picks-and-shovels equities vs. long bonds** | — | OW | Tech capex = 1.02 pp of US real GDP growth (44% of 2.3% growth); labour share down 6.3 pts | Hyperscaler capex cuts; productivity < 1.5% |

## Key Findings

- **Macro-sized capex engine:** Information-processing equipment and software contributed **1.02 pp** to US real GDP growth over the past four quarters vs. **0.30 pp** in 2015–19 (**44%** of 2.3% growth).
- **Physical AI & China geopolitics:** Global industrial robot installations hit **603,307** in 2025; China installed **354,226** (**59%** of the world, **9.2x** the US), with domestic Chinese brands holding **55%** of their home market.
- **Capital captures gains first:** US nonfarm labour share fell from **99.6** to **93.3** (2017 = 100) while median real weekly earnings grew **0.32%/yr**, lifting return on capital and r*.
- **Honest negatives:** Reported transparently in full—including the failed productivity-to-real-yield regression and statistically weak ageing-to-automation link (Spearman rho = 0.48, p = 0.233).

## Repository Contents

| Artifact | Path |
|---|---|
| **Research Paper (PDF, 11 pp)** | [`note/AI_Robotics_Productivity_Neutral_Rate.pdf`](note/AI_Robotics_Productivity_Neutral_Rate.pdf) |
| **Pre-registration (T1–T10)** | [`PREREGISTRATION.md`](PREREGISTRATION.md) |
| **Data ingestion & provenance** | `src/fetch_data.py` (41 FRED series, NY Fed HLW/LW, StatCan, BoC Valet, IFR) |
| **Analysis & charts** | `src/analysis.py`, `src/robotics.py` → `outputs/results.json`, `figures/*.png` |
| **Paper builder** | `note/build_note.py` (WeasyPrint) |
| **Automated QA (147/147)** | `src/qa_check.py` → `outputs/qa_results.txt` |
| **Source trace & defense pack** | [`SOURCES.md`](SOURCES.md), [`QA.md`](QA.md), [`DEFENSE_PACK.md`](DEFENSE_PACK.md) |

## Reproduce

```bash
pip install -r requirements.txt
export FRED_API_KEY="your_fred_api_key"
python src/fetch_data.py
python src/analysis.py && python src/robotics.py
python note/build_note.py
python src/qa_check.py
```

## Author

**Sherif Morsi** · [Portfolio](https://shmorsi.github.io/) · [GitHub](https://github.com/shmorsi) · [LinkedIn](https://www.linkedin.com/in/sherifmorsi-ai/)
