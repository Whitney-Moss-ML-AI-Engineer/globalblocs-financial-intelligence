# Probability Distributions, Mathematical Models & Statistical Models

## Probability distribution lab (SciPy)
The dashboard catalogs 17 distributions with concept summaries, discrete/continuous classification, SciPy names, shape-parameter notes, PMF/PDF, CDF and PPF functions, investment applications, and theory/Python links.

| Distribution | Type | SciPy | Typical modeling use |
|---|---|---|---|
| Binomial | Discrete | binom | Success/event counts |
| Geometric | Discrete | geom | Trials until first event |
| Negative binomial | Discrete | nbinom | Over-dispersed counts |
| Hypergeometric | Discrete | hypergeom | Sampling without replacement |
| Discrete uniform | Discrete | randint | Equal-probability integer baseline |
| Poisson | Discrete | poisson | Event counts and arrivals |
| Beta | Continuous | beta | Probabilities and Bayesian priors |
| Cauchy | Continuous | cauchy | Heavy tails; undefined moments |
| Exponential | Continuous | expon | Waiting times |
| Gamma | Continuous | gamma | Aggregate waiting times |
| Laplace | Continuous | laplace | Robust errors and heavier tails |
| Gumbel max | Continuous | gumbel_r | Maximum extremes |
| Logistic | Continuous | logistic | Logistic error/link foundations |
| Log-logistic | Continuous | fisk | Survival and duration |
| Lognormal | Continuous | lognorm | Positive multiplicative growth |
| Gumbel min | Continuous | gumbel_l | Minimum extremes |
| Triangular | Continuous | triang | Low/mode/high elicited scenarios |

Each entry includes theory and SciPy documentation links. The evaluator returns PMF or PDF, CDF, PPF, mean and variance. Parameterization must be explicit: binomial uses n,p; beta uses a,b; triangular uses SciPy's normalized mode c; lognormal uses log-space shape s; discrete uniform uses low,high. Cauchy mean and variance are undefined.

## Investment applications
- Returns: compare normal, heavy-tail and empirical distributions; never assume Gaussian tails without diagnostics.
- Wealth paths: lognormal/geometric models only where assumptions are justified; use correlated simulations for portfolios.
- Event probabilities: beta priors; binomial, Poisson and negative-binomial count models when assumptions fit.
- Credit/default: survival/hazard, binomial/Poisson and negative-binomial models calibrated to point-in-time data.
- Extreme risk: Gumbel/EVT with block-maxima or peaks-over-threshold validation.
- Fixed income: model rate/spread changes, then reprice cash flows using duration/convexity or full repricing.
- FX/commodities: include fat tails, volatility clustering and regimes; distinguish physical forecasts from risk-neutral derivative pricing.

Distribution choice requires fit diagnostics, tail analysis, dependence assumptions, stationarity review, parameter uncertainty and out-of-sample validation.

## Mathematical modeling catalog
The provided outline names 20 mathematical model entries despite the heading stating 25. To meet the requested 25-model dashboard catalog, five complementary families are added and labeled as platform extensions:
1. Linear equation models
2. Nonlinear equation models
3. Differential equation models (ordinary)
4. Partial differential equation models
5. Integral equation models
6. Matrix algebra models
7. Vector space models
8. State-space models
9. Dynamic systems models
10. Deterministic models
11. Stochastic differential models
12. Markov chain models
13. Queueing theory models
14. Graph theory models
15. Game theory models
16. Network flow models
17. Population growth models
18. Epidemic spread models
19. Control theory models
20. Fractal models
21. Optimization models (platform extension)
22. Integer and combinatorial programming (platform extension)
23. Nonlinear programming (platform extension)
24. Agent-based models (platform extension)
25. Simulation models (platform extension)

Investment links include stochastic price/rate processes, state-space/Kalman estimation, regime transitions, correlation/counterparty networks, market microstructure and constrained portfolio-control research. Other supplied models remain in the general mathematical reference catalog.

## Statistical modeling catalog
The provided outline contains 24 named entries (not 25):
1. Linear regression
2. Multiple regression
3. Logistic regression
4. Probit models
5. Generalized linear models
6. Bayesian models
7. Hierarchical models
8. Mixed effects models
9. Time series models
10. ARIMA
11. GARCH
12. Survival analysis
13. Cox proportional hazards
14. Latent variable models
15. Factor analysis
16. Principal component analysis
17. Structural equation models
18. Cluster analysis
19. Discriminant analysis
20. Hidden Markov models
21. Monte Carlo statistical models
22. Bootstrapping
23. Decision trees
24. Random forests
25. Multivariate analysis models

Extensions include gradient boosting, support vector regression, copulas, EVT, regime switching, stochastic volatility, LSTM, GRU and Transformers.

## Python implementation and API
- Backend catalog: distribution_catalog.py
- Evaluator: probability_models.py
- Tests: test_probability_models.py
- GET /api/v1/probability-distributions/catalog
- POST /api/v1/probability-distributions/evaluate
- Request fields: distribution, shape_args, loc, scale, x_values, probabilities.
- SciPy is an explicit dependency.

## Model governance
Record sample window, frequency, adjustment method, fitted parameters, estimation uncertainty, goodness-of-fit, tail tests, dependence, calibration, version and data timestamp. No distribution fit or illustrative simulation is a live recommendation or order trigger.
