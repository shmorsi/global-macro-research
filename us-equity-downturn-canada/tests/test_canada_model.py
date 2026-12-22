"""Integrity checks for the US Equity Downturn -> Canada Transmission study."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_metrics_complete():
    m = json.loads((ROOT / "outputs" / "metrics.json").read_text())
    assert len(m["episodes"]) == 5
    for e in m["episodes"]:
        assert e["sp500_pct"] < 0
        assert e["usdcad_pct"] > 0, "USD/CAD rose in all 5 historical US equity bear markets"
        assert e["boc_ep_bp"] is not None
    assert m["betas"]["tsx_down_2pct"]["beta"] > m["betas"]["tsx_all"]["beta"]
    assert sum(s["prob_pct"] for s in m["scenarios"]) == 100


def test_pdf_and_charts_exist():
    assert (ROOT / "outputs" / "US_Equity_Downturn_Canada_Transmission_Report.pdf").stat().st_size > 50_000
    for name in [
        "01_historical_drawdowns_transmission.png",
        "02_downside_beta_and_trade.png",
        "03_household_debt_and_scenarios.png",
    ]:
        assert (ROOT / "outputs" / "charts" / name).exists()
