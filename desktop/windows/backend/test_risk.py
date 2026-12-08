import pytest
from risk import Position, analyze_concentration

def test_equal_weight_portfolio():
    result = analyze_concentration([Position("AAA", 50), Position("BBB", 50)])
    assert result["total_market_value"] == 100
    assert result["hhi"] == 0.5
    assert result["effective_number_of_holdings"] == 2.0

def test_concentration_flag():
    result = analyze_concentration([Position("AAA", 80), Position("BBB", 20)])
    assert any("25%" in flag for flag in result["flags"])

def test_reject_negative_market_value():
    with pytest.raises(ValueError):
        analyze_concentration([Position("AAA", -1), Position("BBB", 2)])

def test_empty_portfolio():
    assert analyze_concentration([])["total_market_value"] == 0.0
