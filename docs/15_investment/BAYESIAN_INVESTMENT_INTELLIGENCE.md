# Bayesian Investment Intelligence Engine

## Role in GlobalBLOCS
Bayesian inference is a first-class analytical layer across equities, sovereign/Treasury, municipal, corporate-credit, FX, money-market and commodity research. It updates explicit prior beliefs with timestamped evidence and reports posterior distributions, uncertainty intervals and probabilities. It must not turn a posterior probability into an unattended order.

## Bayes' theorem
P(H|E) = P(E|H) P(H) / P(E)
- H: a clearly defined hypothesis, such as next-period excess return being positive.
- E: observed evidence available at the forecast timestamp.
- Prior P(H): belief before new evidence.
- Likelihood P(E|H): probability of that evidence under the hypothesis.
- Evidence P(E): normalizing probability across hypotheses.
- Posterior P(H|E): updated belief after evidence.
For continuous parameters, use Bayes' rule with densities and integrate over parameter uncertainty. Do not treat correlated indicators as independent evidence.

## Dashboard modules
1. Bayesian overview: prior, evidence, likelihood, posterior, timestamp, data lineage, prior sensitivity and credible intervals.
2. Bayesian return forecast: posterior distribution for expected return and posterior predictive distribution for a future return.
3. Event probability tracker: probability of benchmark outperformance, positive excess return, credit downgrade/default event or macro regime.
4. Bayesian factor model: update factor exposures and coefficients as observations arrive.
5. Bayesian regime monitor: posterior probabilities for expansion, slowdown, inflation shock, tightening/easing and high/low volatility regimes.
6. Bayesian model comparison: marginal likelihood/Bayes factors where defensible, posterior model probabilities and model-averaged forecasts.
7. Portfolio layer: posterior expected returns and covariance uncertainty feed constrained allocation research, posterior predictive portfolio paths, downside probabilities and target-attainment probabilities.
8. Prior and evidence audit: prior source, elicitation method, likelihood, data windows, missing data, revisions, posterior update history and model version.

## Implemented first-stage conjugate models
### Beta-Binomial event model
Prior: p ~ Beta(alpha, beta). For s observed successes and f failures:
- Posterior: p|data ~ Beta(alpha+s, beta+f).
- Posterior mean: (alpha+s)/(alpha+beta+s+f).
- Dashboard: 95% credible interval and P(p > threshold | data).
Use for event probabilities only when observations are Bernoulli trials with a stable event definition. Overlapping rolling windows require dependence adjustment.

### Normal-Inverse-Gamma return model
Baseline likelihood: x_i | mu,sigma² ~ Normal(mu,sigma²), with conjugate NIG prior:
- mu | sigma² ~ Normal(mu0, sigma²/kappa0)
- sigma² ~ Inverse-Gamma(alpha0,beta0)
Posterior:
- kappa_n = kappa_0+n
- mu_n = (kappa_0 mu_0+n xbar)/(kappa_0+n)
- alpha_n = alpha_0+n/2
- beta_n = beta_0 + 1/2 sum((x_i-xbar)^2) + kappa_0 n (xbar-mu0)^2/[2(kappa_0+n)]
The unknown mean has a Student-t posterior. A future observation has a wider Student-t posterior predictive distribution. Dashboard displays posterior mean estimate, 95% credible interval for the unknown mean, predictive interval and probability next-period return exceeds a user-specified hurdle. Inputs and hurdle must use the same return frequency and decimal units.

## Planned advanced Bayesian models
- Bayesian linear/multifactor regression: posterior coefficients, factor uncertainty, shrinkage priors (Gaussian, Laplace/Bayesian lasso, horseshoe).
- Bayesian VAR: joint macro/market forecasts and impulse-response uncertainty.
- Bayesian stochastic volatility and GARCH variants.
- Hidden Markov/regime-switching models: posterior state probabilities and transition uncertainty.
- Hierarchical models: partial pooling across securities, sectors, issuers, countries and maturities.
- Bayesian survival/hazard: credit migration/default intensity and recovery uncertainty.
- Bayesian term-structure models: posterior curve parameters, rate paths, duration/convexity scenarios.
- Bayesian FX/commodity factor models: carry, rate differentials, inventory, roll yield and macro regimes.
- Bayesian model averaging: combine validated models using posterior model probabilities; compare with equal-weight and benchmark baselines.
- Bayesian portfolio optimization: propagate return and covariance uncertainty; constrain leverage, turnover, liquidity, concentration and tax/account rules.

## Asset-class use
- Equities/global exchanges: posterior earnings growth, margin, valuation and excess-return distributions; benchmark-relative event probabilities.
- Treasury/sovereign debt: posterior inflation, policy-rate, yield-curve and term-premium paths.
- Municipal securities: issuer revenue, debt-service coverage, rating migration and default/recovery; tax inputs must be user-confirmed.
- Corporate debt: credit migration, default/recovery, spread changes and callable-bond outcomes.
- FX: posterior currency return and regime probabilities, separating local asset return from currency translation.
- Money markets: policy path, reinvestment yield and liquidity.
- Commodities: supply/demand balance, inventory, futures curve, roll yield and regime probabilities.
Never compare a bond's YTM directly with an equity expected return without accounting for duration, default, call, tax, liquidity and reinvestment risk.

## API
- POST /api/v1/bayesian/beta-binomial
- POST /api/v1/bayesian/return-update
Both validate inputs and return explicit assumptions and limitations. The NIG model is a baseline for same-frequency decimal simple returns; it is not robust to all fat tails, autocorrelation, volatility clustering or structural breaks.

## Governance and validation
- Elicit priors transparently; show weakly informative alternatives and prior-predictive checks.
- Run sensitivity analysis over prior hyperparameters and alternative likelihoods.
- Prevent look-ahead, survivorship and revision leakage; use point-in-time data.
- Use walk-forward validation and calibration diagnostics (Brier/log score, PIT, interval coverage, reliability plots).
- Compare to frequentist, historical, factor, shrinkage and naive benchmarks.
- Account for multiple testing, selection bias, overlapping observations and dependence.
- Report posterior uncertainty separately from parameter, model and data uncertainty.
- Keep immutable audit records of prior, likelihood, evidence, posterior, source timestamps and code/model version.
- A high posterior probability is not a guarantee; model misspecification remains possible.

## References
- SciPy statistical distributions: https://docs.scipy.org/doc/scipy/reference/stats.html
- PyMC Bayesian modeling: https://www.pymc.io/
- Stan documentation: https://mc-stan.org/docs/
- Bayesian Data Analysis, Gelman et al.: https://www.stat.columbia.edu/~gelman/book/
- Statistical Rethinking, McElreath: https://xcelab.net/rm/
