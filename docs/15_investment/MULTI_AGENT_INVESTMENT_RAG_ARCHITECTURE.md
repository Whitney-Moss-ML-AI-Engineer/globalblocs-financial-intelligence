# Multi-Agent Investment Intelligence & Portfolio Management RAG

**Status:** Architecture specification / Phase 0  
**Parent platform:** GlobalBLOCS Financial Intelligence

## 1. Mission and boundaries

Build an evidence-grounded, multi-agent investment research and portfolio decision-support system combining RAG, deterministic financial calculations, econometrics, classical machine learning, deep learning, portfolio optimization, tax-aware analysis, and wealth-planning workflows.

The system researches securities and markets, analyzes authorized brokerage positions, evaluates risks, proposes portfolio allocations, simulates rebalances, and prepares order tickets. It does not promise a return or treat a target return as a forecast.

The requested 80–90% return is an aspirational scenario target. Before evaluating it, the user must specify the time horizon. The system must show the probability of reaching the target under explicit assumptions, probability of loss, volatility, drawdown, liquidity, leverage/concentration requirements, benchmark comparison, and after-fee/after-tax estimates where supportable. If the target cannot be pursued within the approved risk budget, the system must say so rather than silently increase risk.

This specification assumes personal-use research and decision support. Commercial advisory use, discretionary account management, or managing other people's money requires securities counsel to assess registration, fiduciary, broker-dealer, custody, privacy, advertising, and recordkeeping obligations before launch.

## 2. Non-negotiable design principles

1. Evidence before generation: LLMs explain and synthesize; they are not the source of financial facts.
2. Deterministic finance: prices, returns, ratios, tax-lot calculations, portfolio weights, risk statistics, and order quantities come from tested code and traceable datasets.
3. Point-in-time correctness: each observation has effective date, publication timestamp, ingestion timestamp, source, currency, units, adjustment policy, and revision/vintage metadata where available.
4. Prevent look-ahead, survivorship, and restated-data leakage.
5. Forecasts include distributions, assumptions, calibration diagnostics, and abstention when evidence is insufficient.
6. The account owner controls permissions, investment mandate, risk limits, and each order instruction unless a separately approved legal and broker framework permits another workflow.
7. Read-only brokerage access is the default. Trading scopes remain disabled until separately reviewed and enabled.
8. Tax outputs are estimates and planning flags, not filed returns or professional tax advice.
9. Fail closed on stale data, missing prices, conflicting sources, model drift, API errors, or risk-limit breaches.
10. Every recommendation and order ticket is auditable: inputs, source lineage, model versions, constraints, approval, and execution outcome.

## 3. Multi-agent architecture

A supervisor/orchestrator delegates bounded tasks to specialists using typed, schema-validated messages. Agents cannot directly call brokerage order endpoints. Only a separate order gateway can communicate with a broker, and it independently enforces approval and policy rules.

### Supervisor / Investment Committee Orchestrator
- Classifies the request: research, portfolio review, risk event, tax question, planning, or order workflow.
- Creates a bounded task plan and delegates to specialist agents.
- Requires structured outputs, evidence IDs, as-of dates, and limitations.
- Resolves conflicts by requesting evidence or returning uncertainty.
- Cannot override the risk engine, user permissions, or order approval gates.

### Specialist agents

| Agent | Responsibilities |
|---|---|
| Market & Macro Economist | Business cycle, inflation, rates, yield curves, liquidity, commodities, FX, macro scenarios |
| Fundamental Research Analyst | Revenue, margins, balance sheet, cash flow, guidance, filings, management and governance risks |
| Quantitative Researcher | CAPM, factor models, expected return, volatility, correlation, regimes |
| ML/DL Research Agent | Forecasting, classification, anomaly detection, NLP, validation, drift |
| Valuation Agent | DCF, multiples, dividend models, scenario valuation, sensitivity |
| Portfolio Construction Agent | Allocation, constraints, diversification, optimization, rebalancing proposals |
| Independent Risk Officer | VaR/ES, stress tests, drawdown, concentration, liquidity, factor and sector exposures |
| Tax Planning Agent | Holding-period flags, realized gain/loss estimates, wash-sale review flags, asset-location scenarios |
| Wealth Planning Agent | Goals, horizon, liquidity needs, cash reserve, contribution/withdrawal scenarios |
| Behavioral & Sentiment Agent | News, filings, earnings-call tone, sentiment, event and crowding signals |
| Compliance & Source Governance Agent | Source licenses, provenance, conflicts, restricted information, disclosures, audit checks |
| Independent Challenger Agent | Red-team thesis, falsification, downside cases, alternative explanations |
| Execution Readiness Agent | Validates an approved ticket, market status, buying power, price bounds, duplicate orders; cannot invent approval |

Each agent returns structured fields: conclusion, evidence IDs, source class, observation period, confidence, contrary evidence, missing data, and limitations. Free-form prose alone is not an acceptable contract.

## 4. RAG data architecture

Maintain separate access-controlled corpora instead of one undifferentiated vector index:

1. Official filings: SEC filings, issuer reports, earnings releases, official transcripts.
2. Macro and economics: FRED, BEA, BLS, Treasury, central banks, official international statistics.
3. Market research: licensed quotes, historical prices, corporate actions, index and factor data.
4. Investment methodology: approved research and methodology sources, subject to licensing.
5. Regulatory and tax: SEC, FINRA, IRS, Treasury, state regulator materials, broker agreements.
6. Private portfolio: user's authorized positions, tax lots, statements, goals, and planning documents; strict per-user isolation.
7. News and sentiment: licensed news and timestamped public information.
8. Model registry: model cards, experiment reports, validation results, drift reports.

Private account records must never enter a shared corpus. Keep normalized private records in the relational database; use vector retrieval only for permitted unstructured documents. Never put credentials, access tokens, account passwords, or full payment credentials into prompts, logs, or vector indexes.

### Retrieval flow

1. Parse question and identify user/account scope.
2. Apply authorization and tenant filters before retrieval.
3. Resolve entities and dates: ticker, issuer, CUSIP/ISIN, account, fiscal period, filing type.
4. Query structured SQL for numeric, transaction, or position questions.
5. Retrieve lexical and semantic passages for explanatory evidence.
6. Rerank by source authority, recency, relevance, and diversity.
7. Verify point-in-time availability and conflicting/revised values.
8. Build an evidence packet with citations, source, timestamps, units, currency, fiscal period, and quality flags.
9. Ask agents to analyze only approved evidence and calculations.
10. Run an independent challenge and risk check.
11. Return answer, alternatives, risks, uncertainty, and citations.

### Suggested implementation

- PostgreSQL as system of record.
- pgvector for semantic retrieval; PostgreSQL full-text search or a dedicated service for lexical retrieval.
- Custom retrieval orchestration; no mandatory LangChain or LlamaIndex dependency.
- Object storage for immutable source artifacts and statements.
- Redis/Celery or equivalent for ingestion, schedules, and model jobs.
- OpenAI API through a provider abstraction; optional local model for permitted private workloads.
- Pydantic and JSON Schema for agent contracts.
- Versioning for models, prompts, embeddings, chunkers, and evaluation sets.

## 5. Quantitative, machine-learning, and deep-learning workbench

### Classical models
- CAPM: expected return = risk-free rate + beta × expected market risk premium.
- Multi-factor models: market, size, value, profitability, investment, momentum, quality, low volatility, and approved macro factors.
- Linear, ridge, LASSO, elastic net, logistic regression, KNN, decision trees, random forests, gradient boosting, SVM/SVR.
- PCA/ICA, K-means, DBSCAN, regime clustering, anomaly detection.
- Time-series baselines: historical mean, random walk, ARIMA/SARIMAX, exponential smoothing, GARCH-family volatility.
- Portfolio methods: mean-variance, minimum variance, risk parity, Black-Litterman, CVaR/expected-shortfall optimization, constrained factor allocation.

### Deep learning and NLP
- LSTM/GRU/Temporal CNN/Transformer models for time-series research.
- Temporal Fusion Transformer or other sequence models only after baseline comparison.
- FinBERT or another finance-domain NLP model for filings, earnings calls, and news sentiment.
- Named-entity recognition and event extraction for issuer, product, regulatory, litigation, and supply-chain events.
- Retrieval-grounded summarization for filings and transcripts.
- Graph analytics for issuer-supplier-customer-bank-sector exposure relationships.

### Validation requirements
- Chronological train/validation/test splits and rolling or expanding-window walk-forward validation.
- Purged/embargoed validation where overlapping labels or event windows create leakage.
- Compare complex models with naive and simple statistical baselines.
- Report MAE, RMSE, directional accuracy, precision/recall, calibration, turnover, transaction-cost-adjusted return, Sharpe, Sortino, maximum drawdown, CVaR, and benchmark-relative performance as applicable.
- Use bootstrap confidence intervals and regime/subperiod analysis.
- Backtests include spreads, commissions/fees, slippage, market impact assumptions, liquidity, corporate actions, delistings, realistic order timing, and taxes where modeled.
- A high historical return or Sharpe ratio alone never qualifies a model for production.
- Require paper trading/shadow operation and signed model approval before production use.

## 6. Return objective and portfolio policy

An 80–90% target is not a standalone optimizer objective. The system must request a time horizon and report:
- Total return and annualized return separately.
- Probability of reaching the target under stated assumptions.
- Probability of loss and underperformance versus a benchmark.
- Expected volatility, downside deviation, maximum drawdown, VaR/ES, and recovery time.
- Best/base/worst-case scenarios and sensitivity to valuation, rates, earnings, and volatility.
- Required leverage, concentration, or turnover, if any, and associated tail risks.
- Net-of-fees and, where tax lots are available, estimated after-tax outcomes.

Portfolio optimization should maximize a user-approved risk-adjusted objective subject to explicit constraints, not chase a headline return. Constraints may include maximum position/sector/issuer weight, minimum liquidity, cash reserve, no leverage, no options, excluded industries, tax-lot restrictions, account type, and maximum turnover. Defaults are conservative and require user confirmation.

If the target is implausible within acceptable risk limits, the system must explain why and present alternatives rather than silently increasing risk.

## 7. Tax and wealth-management decision support

- Separate taxable brokerage, traditional IRA, Roth IRA, futures, and cash accounts.
- Track tax lots, acquisition date, holding period, cost basis, proceeds, fees, realized/unrealized gain/loss, and basis-quality status.
- Flag potential wash-sale windows across connected accounts when coverage permits; do not claim complete detection if external or spouse accounts are unavailable.
- Model tax-location and withdrawal scenarios only with user-confirmed assumptions.
- Distinguish tax estimates from actual tax liability.
- Link tax rules to dated IRS publications and applicable law; flag effective dates and changes.
- Never initiate tax-lot sales or withdrawals without explicit approval and appropriate review.
- Wealth planning includes goals, horizon, liquidity, emergency reserve, debt obligations, contributions, withdrawals, beneficiaries, and estate-planning prompts; it does not replace licensed legal or tax professionals.

## 8. Portfolio review and rebalancing lifecycle

### Stage A — Read-only assessment
- Connect authorized brokerage accounts with read-only scopes.
- Reconcile positions, cash, tax lots, pending orders, corporate actions, and balances.
- Label stale, missing, estimated, or conflicting fields.
- Generate allocation, exposure, concentration, performance, and risk reports.

### Stage B — Research and proposal
- Generate candidates from an approved investable universe.
- Run fundamental, quantitative, macro, valuation, sentiment, and risk analysis.
- Challenger agent attempts to falsify each thesis.
- Portfolio engine compares current holdings with alternatives under the approved mandate.
- Produce a proposed target allocation and trade-by-trade impact preview.

### Stage C — User approval
- Display each proposed order separately with account, ticker, side, quantity, order type, limit price if applicable, estimated notional, fees, tax-lot impact, thesis, risk impact, and timestamp.
- Require a discrete, contemporaneous affirmative instruction for each order where required by the broker agreement.
- Bind approval to the exact immutable order payload; expire approval if price, quantity, account, or another material field changes.
- No blanket approval, inferred consent, unattended model-generated trading, or LLM-only authorization.

### Stage D — Broker preview and execution
- Recheck account, buying power, market session, quote freshness, order status, duplicate submission, and risk limits.
- Request broker order preview when available.
- Submit only the specifically approved order and only if broker contract and applicable law permit.
- Capture broker acknowledgement, order ID, fill/partial fill/rejection, fees, and timestamps.
- Reconcile positions and cash after execution.
- Stop order activity on mismatch, rejection, stale quote, duplicate, outage, or risk breach.

### Stage E — Monitoring
- Daily and event-driven portfolio risk checks.
- Drift alerts and proposed rebalance tickets; no silent order execution.
- Model drift, data drift, stale-source, and API-health monitoring.
- Global kill switch, per-account disable switch, per-strategy disable switch, and read-only fallback.

## 9. Brokerage API constraints

E*TRADE documents account/position access, quotes, order preview, order placement, modification, cancellation, and status functions. However, its published API Developer Licensing Agreement Section 4.9 prohibits algorithmic or automated order generation and requires each order to be based on a discrete, contemporaneous, specific instruction. The agreement also addresses third-party order authority and explicit instructions/POA.

Therefore:
- Do not implement unattended or autonomous E*TRADE trading.
- Keep the E*TRADE adapter read-only by default.
- A per-order user-approved workflow may be considered only after current broker approval, agreement review, and legal review.
- API availability does not mean a particular use is permitted.
- For any other broker, review current API terms, automation permissions, account eligibility, OAuth scopes, order controls, and regulatory requirements before enabling order placement.
- Use sandbox first; never use production credentials in development or tests.

References:
- https://developer.etrade.com/getting-started/
- https://us.etrade.com/l/f/agreement-library/api-developer-licensing-agreement

## 10. Regulatory, privacy, and security governance

This project begins as a personal research and decision-support tool. Personalized investment advice, discretionary account management, or services to others for compensation may trigger federal/state investment-adviser, broker-dealer, fiduciary, custody, privacy, advertising, recordkeeping, and other obligations. Obtain securities counsel review before offering it as a service or enabling discretionary management.

Controls:
- Documented investment mandate and risk profile.
- Clear disclosures of model scope, assumptions, conflicts, limitations, and fees.
- Compliance review of registration and licensing requirements.
- Encryption in transit and at rest; KMS-backed secrets; OAuth; least privilege; MFA.
- No broker credentials or tokens in source code, prompts, logs, vector indexes, or analytics events.
- Immutable append-only audit events for data access, recommendations, approvals, order previews, and order outcomes.
- Role-based access, per-account isolation, retention/deletion policy, incident response, backup/restore tests.
- Retrieved content is untrusted evidence, never executable instruction.
- Dependency scanning, SAST, secrets scanning, penetration testing, threat modeling, and disaster recovery.
- Model cards, data sheets, change approvals, reproducibility, and rollback.

References:
- https://www.sec.gov/im-guidance-2017-02.pdf
- https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-45

## 11. Proposed repository layout

    src/globalblocs/
      investment/
        agents/
          orchestrator.py
          macro_agent.py
          fundamental_agent.py
          quant_agent.py
          ml_dl_agent.py
          valuation_agent.py
          portfolio_agent.py
          risk_agent.py
          tax_agent.py
          wealth_agent.py
          challenger_agent.py
          compliance_agent.py
        rag/
          corpora.py
          hybrid_retriever.py
          reranker.py
          evidence_packet.py
          citation_validator.py
        data/
          market_data.py
          sec_edgar.py
          economic_data.py
          corporate_actions.py
          broker_readonly.py
        models/
          expected_returns.py
          factor_models.py
          forecasting.py
          regime_detection.py
          validation.py
          model_registry.py
        portfolio/
          holdings.py
          exposures.py
          optimizer.py
          rebalance.py
          tax_lots.py
          stress_testing.py
        execution/
          order_ticket.py
          approval_policy.py
          broker_adapter.py
          kill_switch.py
        governance/
          policy_engine.py
          audit.py
          disclosures.py
          suitability_profile.py

## 12. Proposed API surface

- GET /api/v1/investment/health
- POST /api/v1/investment/research
- POST /api/v1/investment/portfolio/analyze
- POST /api/v1/investment/risk/stress-test
- POST /api/v1/investment/forecast/scenario
- POST /api/v1/investment/portfolio/propose-rebalance
- POST /api/v1/investment/orders/{ticket_id}/preview
- POST /api/v1/investment/orders/{ticket_id}/approve
- POST /api/v1/investment/orders/{ticket_id}/submit (disabled until broker/legal authorization and policy gates pass)
- GET /api/v1/investment/audit/{event_id}

Approval must bind to a specific immutable order payload; a changed payload requires a new approval.

## 13. Dashboard modules

1. Investment overview and account coverage.
2. Holdings, tax lots, and cash.
3. Macro and market regime.
4. Security screener and research pipeline.
5. Fundamental analysis and valuation.
6. ML/DL forecasts and validation.
7. Portfolio construction and scenario comparison.
8. Risk cockpit: drawdown, concentration, factor, sector, liquidity, VaR/ES.
9. Tax-aware planning.
10. Wealth goals and contribution/withdrawal scenarios.
11. Proposed orders and approval queue.
12. Model governance, data lineage, and audit history.

Every page labels live, delayed, end-of-day, stale, estimated, and illustrative data distinctly.

## 14. Delivery plan and acceptance gates

### Gate 0 — Policy and requirements
Confirm personal-use versus commercial use; horizon, risk tolerance, drawdown limit, liquidity needs, permitted assets, account types, benchmark, broker agreement, and regulatory perimeter.
**Acceptance:** approved requirements and explicit prohibition matrix.

### Gate 1 — Read-only portfolio and data foundation
Secure read-only broker adapter, positions, balances, tax lots where supported, quotes, filings, source registry.
**Acceptance:** reconciliation tests and freshness indicators.

### Gate 2 — Evidence-first investment RAG
Separate corpora, hybrid retrieval, citation validation, structured SQL tools, source lineage.
**Acceptance:** retrieval precision/recall tests and grounded-answer evaluation.

### Gate 3 — Quantitative and ML/DL research
Baselines, CAPM/factor models, valuation, risk, time-series models, NLP.
**Acceptance:** walk-forward validation, benchmark and cost comparison, model cards, drift monitoring.

### Gate 4 — Multi-agent investment committee
Specialist agents, challenger, typed contracts, policy engine.
**Acceptance:** agent-disagreement tests, hallucination tests, missing-data abstention, deterministic calculation verification.

### Gate 5 — Portfolio simulation and paper trading
Optimizer, tax-lot simulation, stress tests, proposed rebalances, shadow execution.
**Acceptance:** reproducible backtests, risk-limit enforcement, paper-trading reconciliation.

### Gate 6 — Order-ticket workflow (not autonomous trading)
Per-order user instruction, broker preview, duplicate prevention, kill switch, audit.
**Acceptance:** broker and legal approval, sandbox tests, user acceptance, operational runbook.

### Gate 7 — Production monitoring
Security testing, disaster recovery, model monitoring, source health, periodic policy review.
**Acceptance:** signed release checklist and rollback rehearsal.

## 15. Initial defaults pending user confirmation

- Personal-use research and decision support only.
- Read-only brokerage access.
- No leverage, margin, short selling, options, futures, or crypto trading enabled by default.
- No automatic or unattended order generation.
- Every proposed position change requires explicit order-level approval.
- No 80–90% return promise; evaluate it only as a time-bound scenario target.
- Preserve the existing GlobalBLOCS source registry, data layers, and custom RAG direction.
