"""Conjugate Bayesian models for transparent investment research."""
from math import sqrt
from scipy.stats import beta as beta_dist, t as student_t

def beta_binomial_update(prior_alpha, prior_beta, successes, failures, threshold=0.5):
    if prior_alpha <= 0 or prior_beta <= 0:
        raise ValueError("Beta prior alpha and beta must be positive.")
    if successes < 0 or failures < 0 or int(successes) != successes or int(failures) != failures:
        raise ValueError("Successes and failures must be non-negative integers.")
    if not 0 <= threshold <= 1:
        raise ValueError("threshold must be between zero and one.")
    a, b = prior_alpha + successes, prior_beta + failures
    return {"model":"Beta-Binomial conjugate update",
      "prior":{"alpha":prior_alpha,"beta":prior_beta},
      "evidence":{"successes":int(successes),"failures":int(failures)},
      "posterior":{"alpha":a,"beta":b,"mean_probability":a/(a+b),
        "variance":(a*b)/(((a+b)**2)*(a+b+1)),
        "credible_interval_95":[float(beta_dist.ppf(.025,a,b)),float(beta_dist.ppf(.975,a,b))]},
      "probability_parameter_exceeds_threshold":float(beta_dist.sf(threshold,a,b)),
      "interpretation":"Posterior probability that the underlying event probability exceeds the specified threshold."}

def normal_inverse_gamma_update(observations, prior_mu=0.0, prior_kappa=0.01,
                                prior_alpha=2.5, prior_beta=0.0004, hurdle_return=0.0):
    """NIG update; observations and hurdle are decimal simple returns at the same frequency."""
    if not isinstance(observations,list) or not 2 <= len(observations) <= 5000:
        raise ValueError("Provide between 2 and 5000 return observations.")
    if any(not isinstance(x,(int,float)) for x in observations):
        raise ValueError("All return observations must be numeric.")
    if any(x <= -1 or x > 5 for x in observations):
        raise ValueError("Each simple return must be greater than -100% and no more than 500%.")
    if prior_kappa <= 0 or prior_alpha <= 0 or prior_beta <= 0:
        raise ValueError("NIG prior kappa, alpha and beta must be positive.")
    if not isinstance(prior_mu,(int,float)) or not isinstance(hurdle_return,(int,float)):
        raise ValueError("Prior mean and hurdle return must be numeric.")
    n=len(observations); xbar=sum(observations)/n
    ss=sum((x-xbar)**2 for x in observations)
    kn=prior_kappa+n
    mun=(prior_kappa*prior_mu+n*xbar)/kn
    an=prior_alpha+n/2
    bn=prior_beta+.5*ss+(prior_kappa*n*(xbar-prior_mu)**2)/(2*kn)
    df=2*an
    mean_scale=sqrt(bn/(an*kn))
    pred_scale=sqrt(bn*(kn+1)/(an*kn))
    mean_ci=[float(student_t.ppf(q,df,loc=mun,scale=mean_scale)) for q in (.025,.975)]
    pred_ci=[float(student_t.ppf(q,df,loc=mun,scale=pred_scale)) for q in (.025,.975)]
    return {"model":"Normal-Inverse-Gamma conjugate Bayesian return model","observations":n,
      "assumption":"Conditionally IID observations with Gaussian likelihood; one-step predictive distribution is Student-t.",
      "observation_frequency":"Supply and label a consistent return frequency; hurdle uses the same frequency.",
      "prior":{"mu":prior_mu,"kappa":prior_kappa,"alpha":prior_alpha,"beta":prior_beta},
      "sample":{"mean_return":xbar,"sample_variance":ss/(n-1)},
      "posterior":{"mu":mun,"kappa":kn,"alpha":an,"beta":bn,
        "posterior_mean_return":mun,"mean_credible_interval_95":mean_ci},
      "posterior_predictive":{"distribution":"Student-t","degrees_of_freedom":df,
        "location":mun,"scale":pred_scale,"mean_return":mun if df>1 else None,
        "predictive_interval_95":pred_ci,
        "probability_next_period_return_exceeds_hurdle":float(student_t.sf(hurdle_return,df,loc=mun,scale=pred_scale)),
        "hurdle_return":hurdle_return},
      "limitations":["IID Gaussian likelihood is a baseline, not a universal model of market returns.",
        "Volatility clustering, fat tails, structural breaks and cross-asset dependence require richer models.",
        "Posterior probabilities depend on prior, data window, frequency and data quality.",
        "This is a statistical estimate, not a recommendation or order instruction."]}
