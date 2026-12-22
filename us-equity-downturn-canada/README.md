# How Would a Downturn in the US Stock Market Affect Canada?

**North American Macro & Cross-Border Transmission Study — Sherif Morsi**

[Read the 3-page PDF Report](outputs/US_Equity_Downturn_Canada_Transmission_Report.pdf) · [Portfolio](https://shmorsi.github.io/)

## Investment Question & Call

A US stock-market downturn does not hit Canada uniformly—the **type of shock** determines whether Canada cushions the drawdown or amplifies it. Across 1,342 weekly observations (2001–2026) and five major S&P 500 bear markets (2000–2022):

- **Asymmetric downside beta:** S&P/TSX full-sample weekly beta to the S&P 500 is **0.71** (*r* = 0.80), but during US stress weeks (S&P 500 ≤ −2%, *n* = 188), conditional downside beta jumps to **0.92** (mean S&P 500 −3.77%, S&P/TSX −2.76%, Canadian Financials XFN −2.70%, Energy XEG −3.08%).
- **Shock type drives equity divergence:** In valuation/rate shocks (2022: S&P 500 −25.4% vs. TSX −14.3%, 0.56x), Canada outperforms. In demand, credit, or oil recessions (2008–09 GFC, 2015–16 Oil Scare, 2020 COVID), TSX captures **0.83x–1.45x** of the US drop, Canadian goods exports to the US contract **−21% to −42%** peak-to-trough, GoC 10Y yields rally **−57 to −155 bp**, and the Bank of Canada cuts **−25 to −400 bp**.
- **FX & rates are the consistent cushions:** **USD/CAD rose in 5 of 5 historical US equity bear markets (+8.2% to +32.0%)**, and weekly GoC 10Y yield changes track US 10Y Treasuries with a **0.75** beta (*r* = 0.86).
- **2027 domestic amplifier:** Entering 2027 with Canadian household debt at **99.6% of GDP** (+32.6 pp above the US at 67.0%, BIS), **6.4%** unemployment (vs. US 4.0%), and **65.4% ($399.8B)** of Canadian goods exports going to the US, the cleanest defensive expressions in a US downturn are **long GoC 10Y duration** and **structural long USD/CAD** (unhedged USD exposure), rather than assuming TSX equity defensiveness holds in a recession.

## Artifacts

| File | Description |
|---|---|
| [outputs/US_Equity_Downturn_Canada_Transmission_Report.pdf](outputs/US_Equity_Downturn_Canada_Transmission_Report.pdf) | 3-page institutional macro transmission report |
| [src/fetch_and_analyze.py](src/fetch_and_analyze.py) | Live API pipeline (FRED, Bank of Canada Valet, Yahoo Finance) |
| [src/charts.py](src/charts.py) | Generates 300-DPI dual-panel figures |
| [src/build_report.py](src/build_report.py) | Rebuilds the PDF from `outputs/metrics.json` |
| [outputs/metrics.json](outputs/metrics.json) | Audited baseline metrics, 5 drawdown episodes, betas, and hypothetical scenarios |
| [tests/test_canada_model.py](tests/test_canada_model.py) | Automated integrity checks on live outputs |

## Reproducing

```bash
export FRED_API_KEY="your_fred_key"
python3 src/fetch_and_analyze.py
python3 src/charts.py
python3 src/build_report.py
pytest -q
```

*All historical figures are pulled from public APIs (FRED, Bank of Canada Valet, Yahoo Finance). Regression betas are observational associations, not causal estimates. Forward 2027 scenarios and trade expressions are explicitly hypothetical research constructs, not investment advice.*
