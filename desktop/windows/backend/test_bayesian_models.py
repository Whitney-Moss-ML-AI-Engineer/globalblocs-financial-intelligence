import pytest
from bayesian_models import beta_binomial_update, normal_inverse_gamma_update

def test_beta_binomial_update():
    r=beta_binomial_update(2,2,8,2,threshold=.5)
    assert r["posterior"]["alpha"] == 10
    assert r["posterior"]["beta"] == 4
    assert r["posterior"]["mean_probability"] == pytest.approx(10/14)
    assert 0 < r["probability_parameter_exceeds_threshold"] < 1

def test_beta_binomial_rejects_bad_prior():
    with pytest.raises(ValueError): beta_binomial_update(0,2,1,1)

def test_nig_posterior_predictive():
    r=normal_inverse_gamma_update([.01,.02,-.01,.03,.00],hurdle_return=0)
    assert r["observations"] == 5 and r["posterior"]["mu"] > 0
    assert 0 < r["posterior_predictive"]["probability_next_period_return_exceeds_hurdle"] < 1
    assert len(r["posterior_predictive"]["predictive_interval_95"]) == 2

def test_nig_requires_two_observations():
    with pytest.raises(ValueError): normal_inverse_gamma_update([.01])

def test_nig_rejects_return_at_or_below_minus_100_percent():
    with pytest.raises(ValueError): normal_inverse_gamma_update([-.999,-1.0])
