"""Verification suite for Big Debt Cycles & Global Macro Letters."""
import json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def test_73y_debt_and_credit_history():
    qdf = pd.read_csv(ROOT / "data" / "debt_cycles_quarterly.csv")
    assert len(qdf) >= 280
    assert qdf["baa_10y_spread_bps"].dropna().shape[0] >= 280


def test_metrics_integrity():
    m = json.loads((ROOT / "outputs" / "debt_cycle_metrics.json").read_text())
    assert m["latest"]["ca_priv_credit_gdp"]["value"] > m["latest"]["us_priv_credit_gdp"]["value"]
    assert 0.0 <= m["credit_73y_baa"]["percentile"] <= 100.0
    assert (ROOT / "outputs" / "Big_Debt_Cycles_and_Macro_Letters.pdf").stat().st_size > 50_000
