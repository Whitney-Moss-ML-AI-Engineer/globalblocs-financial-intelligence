# Expected Return Intelligence & Daily Investment Selection

## Objective
Add a transparent expected-return engine and daily, human-selected investment research workflow. The plan is four $5,000 contributions during the next 12 months ($20,000 total), with a $75,000 minimum portfolio target. Forecasts are conditional scenarios, not promises.

## Dashboard modules
1. Portfolio target and cash-flow planner: editable starting value, contribution size, four quarterly deposits, target, and 1/3/5-year projections.
2. Expected-return workbench: probability-weighted scenarios; arithmetic/geometric historical returns; CAGR and rolling returns; CAPM/SML; ICAPM; APT; Fama-French 3/5 and Carhart; custom factors; weighted portfolio return; MPT/covariance; minimum variance; risk parity; Black-Litterman; Monte Carlo; Bayesian/time-series/ML/DL.
3. Asset-class research: equities/global exchanges; sovereign/Treasury debt; municipal debt; corporate credit; FX; money markets; commodities; derivatives and alternatives. Each asset class uses its own valuation and risk models.
4. Risk: volatility, beta, covariance, duration, convexity, credit spread, FX exposure, liquidity, drawdown, VaR/expected shortfall, concentration, Sharpe, Sortino, Treynor, Jensen alpha, information ratio, Calmar and Omega.
5. Daily selection inbox: dated shortlist with thesis, return range, required return, model agreement, downside, liquidity, fees, tax/account wrapper, citations, confidence, data freshness and user choice: watch / reject / approve for manual order entry.

## Projection rules
- Four $5,000 deposits total $20,000 in year one, default quarterly at period-end.
- No contributions are assumed in years 2–5 unless the user explicitly changes the plan.
- Probability-weighted expected portfolio value: sum(probability × scenario portfolio value). Model dated contributions and monthly compounding.
- Show downside/base/upside and probability-weighted expected values at 1, 3 and 5 years.
- $75,000 is a target, not a forecast. Show dollar gap and any additional contribution requirement. Do not back-solve an implausible return and label it achievable.
- Keep brokerage and IRA allocations separate for orders, tax and permissions. A consolidated household projection may aggregate them only when clearly labeled.

## Initial illustrative assumptions
The current calculator uses example scenarios: -10% at 25%, +6% at 50%, +12% at 25%. These assumptions are only for exercising the calculator. They are not current market forecasts, personalized recommendations or asset-class estimates. Replace with sourced and backtested assumptions before labeling results predictions.

## Model governance
Record model/version, training window, as-of timestamp, universe, horizon, features, assumptions, probability calibration, benchmark, costs, slippage, tax treatment, missing-data policy and source lineage. Use walk-forward/out-of-sample validation; control survivorship/look-ahead bias, delisted securities, corporate actions, point-in-time fundamentals and leakage. Report forecast error, calibration, Brier score, interval coverage, turnover, drawdown and net-of-cost performance. Show disagreement among models; never translate raw ML scores directly into orders.

## Asset-class model map
- Listed equities/exchanges: dividend-adjusted returns, CAPM/SML, Fama-French/Carhart, quality/value/momentum, valuation and earnings scenarios.
- Treasury/sovereign debt: spot/forward curves, YTM, duration/convexity, term-structure models (Nelson-Siegel, Vasicek, CIR), inflation and reinvestment risk.
- Municipal securities: tax-equivalent yield based on confirmed tax assumptions, call/credit/liquidity risk, issuer and state concentration.
- Corporate bonds: YTM/YTW/YTC, option-adjusted spread, ratings migration/default/recovery, spread duration and convexity.
- FX: carry, forward points, purchasing-power parity, rate differentials, volatility and country/counterparty exposure; separate currency return from local asset return.
- Commodities: futures curve, roll yield, collateral return, convenience yield, inventory and macro regime.
- Derivatives: contract payoff, Greeks, implied volatility and scenario valuation; risk-neutral pricing is not a real-world expected return.
- Cash/money markets: maturity, yield, liquidity and reinvestment assumptions.

## Daily phone workflow
Generate a daily digest only after fresh source data passes timestamp, coverage and quality checks. Future mobile push uses APNs (iOS) / FCM (Android) and a secure in-app inbox. The current Windows desktop foundation has no phone app or push credentials. Notification opens a research card with evidence, scenarios, downside, fees, account fit and choices (watch / reject / approve-for-manual-entry). No unattended trading or background order placement. Any order workflow must respect broker terms and require a discrete, contemporaneous instruction for each specific order where required.

## API contract
- POST /api/v1/expected-return/projection: starting value, contribution amount/frequency/years, target and scenario assumptions; returns 1/3/5-year scenario and expected values.
- GET /api/v1/daily-brief: data-connection status and asset-class coverage; must not fabricate opportunities when no market feed is configured.
- Future endpoints: research opportunities, model validation, notification preferences and notification inbox. Require authentication, consent, encryption, audit trail and data-source licensing.

## Release gates
1. Unit tests for contribution timing, scenario probability validation and negative-return edge cases.
2. Licensed market/reference-data provider configured.
3. Data quality and point-in-time validation.
4. Backtests and walk-forward reports for each supported universe.
5. Mobile app and push infrastructure built and security-reviewed.
6. Legal/compliance review before personalized recommendations are offered to third parties.

## Probability distributions and model registry
The Windows dashboard includes a SciPy probability distribution lab for 17 discrete and continuous distributions, with PMF/PDF, CDF and PPF evaluation, plus learning links. It also displays the supplied mathematical model catalog (20 named entries) and statistical model catalog (24 named entries). See PROBABILITY_DISTRIBUTIONS_AND_MODELING_LAB.md for model descriptions, investment applications, parameterization and validation requirements.

API: GET /api/v1/probability-distributions/catalog and POST /api/v1/probability-distributions/evaluate.


## Bayesian investment intelligence
Bayesian inference is implemented as a dedicated dashboard workbench and documented in BAYESIAN_INVESTMENT_INTELLIGENCE.md. First-stage APIs: POST /api/v1/bayesian/beta-binomial and POST /api/v1/bayesian/return-update. Includes Beta-Binomial event-probability updating and a Normal-Inverse-Gamma return posterior/predictive model, with prior parameters, evidence counts/return samples, credible intervals and probability of exceeding a hurdle. This is an IID Gaussian baseline; robust, multivariate and regime-switching Bayesian models remain planned. The dashboard exposes the assumptions and limitations and does not convert posterior probabilities into automated trades.
