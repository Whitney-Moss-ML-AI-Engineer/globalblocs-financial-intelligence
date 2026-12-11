import pytest
from expected_return import ReturnScenario, build_expected_return_projection, probability_weighted_return, project_portfolio, validate_scenarios

def test_probability_weighted_return():
    rows = [ReturnScenario("down", -.10, .25), ReturnScenario("base", .06, .50), ReturnScenario("up", .12, .25)]
    assert probability_weighted_return(rows) == pytest.approx(.035)

def test_probabilities_must_sum_to_one():
    with pytest.raises(ValueError):
        validate_scenarios([ReturnScenario("bad", .05, .8)])

def test_four_quarterly_contributions_without_growth():
    values = project_portfolio(0, 5000, 4, 1, 0.0)
    assert values["1"] == 20000
    assert values["3"] == 20000
    assert values["5"] == 20000

def test_initial_value_and_contributions():
    assert project_portfolio(1000, 5000, 4, 1, 0.0)["1"] == 21000

def test_target_gap_is_reported():
    result = build_expected_return_projection()
    assert result["total_planned_contributions"] == 20000
    assert result["target_gap_at_year_1"] > 50000
