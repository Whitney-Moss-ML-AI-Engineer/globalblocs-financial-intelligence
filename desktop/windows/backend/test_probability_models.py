import math
import pytest
from probability_models import distribution_catalog, evaluate_distribution

def test_catalog_has_17_distributions():
    assert distribution_catalog()["count"] == 17

def test_binomial_pmf_cdf_ppf():
    r=evaluate_distribution("binom",[10,.5],x_values=[5],probabilities=[.5])
    assert r["evaluations"][0]["pmf"] == pytest.approx(.24609375)
    assert r["evaluations"][0]["cdf"] == pytest.approx(.623046875)
    assert r["quantiles"][0]["ppf"] == 5

def test_beta_pdf():
    assert evaluate_distribution("beta",[2,2],x_values=[.5])["evaluations"][0]["pdf"] == pytest.approx(1.5)

def test_unknown_distribution_rejected():
    with pytest.raises(ValueError): evaluate_distribution("unknown",[],x_values=[1])

def test_invalid_probability_rejected():
    with pytest.raises(ValueError): evaluate_distribution("binom",[5,.5],probabilities=[1.1])

def test_cauchy_moments_undefined():
    r=evaluate_distribution("cauchy",[],x_values=[0])
    assert math.isnan(r["mean"]) and math.isnan(r["variance"])

def test_discrete_scale_parameter_rejected():
    with pytest.raises(ValueError):
        evaluate_distribution("binom",[5,.5],scale=2,x_values=[2])
