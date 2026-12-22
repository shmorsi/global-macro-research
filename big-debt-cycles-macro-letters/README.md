# Big Debt Cycles (1950–2026) & Global Macro Investment Letters

*75-year empirical analysis of US and Canadian sovereign & private debt cycles (testing Ray Dalio's Big Debt Crises framework on live FRED & BIS data), 73-year Moody's Baa–10Y credit-spread cycle percentiles, and dated discretionary Global Macro Investment Letters.*

## Investment Conviction Summary

- **Investment question:** Where do the United States and Canada sit in the long-term sovereign and private debt cycle as of December 2026, does the post-2020 *g − r* debt-erosion tailwind still hold, and how should a global macro book position across rates, FX, and credit?
- **Stated view:** North America faces a structural debt bifurcation: the US has entered **late-cycle sovereign fiscal dominance** (with nominal growth minus 10Y yields *g − r* compressing back toward zero), while Canada carries a massive **private-sector credit overhang** well above US levels. Meanwhile, 30-year US HY credit spreads sit near tight historical percentiles, creating asymmetric downside. We favour **US 2s10s steepeners**, **structural Long USD/CAD**, and **underweight generic US HY beta** in favour of sovereign quality.
- **Evidence:** 10 live FRED & BIS series spanning 1950–2026 (`GFDEGDQ188S`, `TDSP`, `QUSPAM770A`, `QCAPAM770A`, `GDP`, `GS10`, `FEDFUNDS`, `T10Y2Y`, `BAMLH0A0HYM2`, `BAMLC0A0CM`) including 73 years of Moody's Baa–10Y credit spreads (1953–2026) plus live ICE BofA HY/IG OAS, five historical regime decompositions, and two dated macro investment letters with explicit sizing and invalidation rules.
- **Key risks:** Renewed inflation re-accelerating Core PCE >3.5% (bear-flattening the curve), or prolonged goldilocks growth keeping HY spreads tight and creating negative carry on credit hedges.
- **What would change the view (invalidation):** US 2s10s breaking −15 bps on hawkish Fed hikes; Canadian productivity rebounding >1.5% y/y alongside BoC–Fed 2Y convergence inside −75 bps; or fiscal consolidation stabilizing US federal debt/GDP.

## Charts

![Big Debt Cycles and g-r](outputs/charts/01_big_debt_cycles_g_minus_r.png)
![73-Year Credit Spread Cycle (1953–2026)](outputs/charts/02_credit_cycle_73y.png)

## Artifacts

| File | Description |
|---|---|
| [`outputs/Big_Debt_Cycles_and_Macro_Letters.pdf`](outputs/Big_Debt_Cycles_and_Macro_Letters.pdf) | Institutional research report & dated Global Macro Investment Letters (PDF) |
| `src/fetch_data.py` | Live 75-year FRED & BIS ingestion with `data/provenance.json` |
| `src/model.py` | Debt-cycle regime decomposition (*g − r*) & 30-year credit-percentile engine |
| `src/charts.py` | 300-DPI institutional charts |
| `src/build_report.py` | WeasyPrint PDF report builder |
| `tests/test_debt_cycles.py` | Pytest verification suite |

## Author

**Sherif Morsi** · [Portfolio](https://shmorsi.github.io/) · [GitHub](https://github.com/shmorsi) · [LinkedIn](https://www.linkedin.com/in/sherifmorsi-ai/)
