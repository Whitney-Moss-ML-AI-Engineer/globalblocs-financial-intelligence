# GlobalBLOCS Financial Intelligence Platform

**Institutional Macroeconomic & Financial Market Analysis Framework**

GlobalBLOCS is a systems-engineered financial intelligence platform designed to integrate official economic, financial, regulatory, and market data into reproducible analytics, machine learning, and AI-assisted research workflows.

## Mission

Build a transparent, auditable financial intelligence system that connects:

**Official Data Sources → Data Engineering → Features & Indicators → Statistical/ML Models → Risk Intelligence → AI-Assisted Research → Human Decision Support**

The platform is intended for research, portfolio development, quantitative analysis, financial risk analysis, and ML/AI engineering demonstration.

## Dashboard

A graphical end-user interface is now included at `dashboard/index.html`. It provides navigation for Overview, Economics, Markets, ML/Deep Learning, and Data Explorer workflows, with filters, KPI cards, trend charts, risk monitoring, model selection, and JSON export. The current UI uses clearly labeled illustrative data for offline interface testing; production integration should connect it to validated Gold-layer datasets or an API service.

See `dashboard/README.md` for the integration plan.

## Analytical Domains

1. Economic Cycle
2. Corporate Financial Health
3. Banking System
4. Institutional Investors
5. Credit Markets
6. Derivatives Markets
7. Structured Finance
8. Consumer Economy
9. Market Sentiment
10. International Finance
11. Monetary Policy
12. Risk & Compliance

## Systems Engineering Lifecycle

Mission Need → Stakeholders → Requirements → Architecture → Trade Studies → Design → Data Engineering → ML/AI Development → Integration → Verification → Validation → Deployment → Operations → Monitoring → Retirement

## Data Sources

The project prioritizes official/public sources including Federal Reserve/FRED, BEA, BLS, Census, SEC EDGAR/XBRL, FDIC, OCC, CFTC, FINRA, CFPB, U.S. Treasury, and PCAOB.

## Architecture

- **Bronze:** raw API responses, filings, CSV/JSON/XML/XBRL and source documents
- **Silver:** parsed, normalized, validated, deduplicated data
- **Gold:** analytical indicators, ratios, time series and engineered features
- **Intelligence:** statistical models, ML predictions, anomaly detection, regimes, risk measures and AI-assisted research

## Important Design Principle

LLMs are not treated as the source of truth. Deterministic official data and reproducible analytics remain authoritative; retrieval and AI layers operate on top of validated evidence.

## Status

**Phase 1 — Dashboard API Foundation + UI Integration**

The repository establishes systems-engineering documentation, requirements, architecture, source registry, Python package structure, testing strategy, development roadmap, and an end-user dashboard connected to a FastAPI service boundary. The API currently uses explicitly labeled demo observations; validated Gold-layer production data will replace the demo repository incrementally.

## Disclaimer

This project is an educational and engineering research platform. It is not investment, legal, accounting, tax, or regulatory advice. Model outputs are experimental unless explicitly validated and documented.

## License

MIT


## 12-Domain U.S. Financial Intelligence Expansion

The repository now includes an official-source architecture covering Economic Cycle, Corporate Financial Health, Banking System, Institutional Investors, Credit Markets, Derivatives Markets, Structured Finance, Consumer Economy, Market Sentiment, International Finance, Monetary Policy, and Risk & Compliance.

See `configs/us_official_data_sources.yaml` for the machine-readable source registry; `docs/07_database/RDBMS_OUTLINE.md` for the RDBMS curriculum/design standard; `docs/08_architecture/SOFTWARE_STACK.md` for the production stack; and `database/schema.sql` for the PostgreSQL reference schema.

Restricted financial-crime datasets such as SAR, CTR, and FBAR are explicitly classified as restricted rather than treated as public API sources.


## Dashboard Implementation

The dashboard now has a modular UI and FastAPI service boundary:

- `dashboard/index.html` — presentation shell
- `dashboard/styles.css` — responsive dashboard styling
- `dashboard/app.js` — API client, filters, state, and export
- `src/globalblocs/api/main.py` — FastAPI endpoints
- `docker-compose.yml` — local API container
- `docs/10_analytics/DASHBOARD_IMPLEMENTATION.md` — integration and security contract

Run locally with `pip install -e .` and `PYTHONPATH=src uvicorn globalblocs.api.main:app --reload --port 8000`. The dashboard falls back to clearly labeled demo mode when the API is unavailable.


## Global Market & Regulatory Expansion

GlobalBLOCS now includes a country-institution source model covering stock exchanges, central banks, banking/prudential supervisors, securities regulators, trade/customs authorities, national statistics offices, finance ministries, and sector agencies. The global registry is in `configs/global_market_regulatory_sources.yaml` and the implementation specification is in `docs/12_global_markets/GLOBAL_MARKETS_AND_REGULATORY_DATA.md`.

The database extension adds jurisdiction, market venue, regulator, classification, sector, trade-observation, market-observation, and sector-observation structures in `database/migrations/002_global_markets_regulatory.sql`.

Global cross-validation sources include WFE exchange statistics, BIS financial statistics, WTO trade statistics, UN Comtrade, IMF, World Bank, OECD, IOSCO and BCBS. National sources remain authoritative where available.


## Retrieval-Augmented Generation (RAG) and Client Applications

- RAG architecture and governance: `docs/13_rag/GLOBALBLOCS_RAG_SYSTEM.md`
- Classical ML algorithm catalog: `configs/ml_algorithm_catalog.yaml`
- 25 configurable analytical coverage groups: `configs/global_blocs.yaml`
- Initial repository lexical retriever: `src/globalblocs/rag/retriever.py`
- RAG API: `src/globalblocs/api/rag_routes.py`

The starter exposes `GET /api/v1/rag/health`, `POST /api/v1/rag/query`, and `POST /api/v1/rag/refresh`. The first implementation uses repository-local TF-IDF retrieval and returns source-linked evidence. Optional local Ollama generation can be enabled with GLOBALBLOCS_OLLAMA_URL and GLOBALBLOCS_OLLAMA_MODEL; semantic embeddings/vector search are not configured. Protect the refresh endpoint with administrator authentication before deployment. Desktop and mobile client architecture is documented in `docs/08_architecture/CLIENT_APPLICATION_ARCHITECTURE.md`, and algorithm-to-investment research mappings are in `docs/13_rag/ML_ALGORITHMS_TO_INVESTMENT_RESEARCH.md`.

Investment research must use point-in-time data, chronological validation, baseline comparisons, realistic costs, and human review. yfinance is a convenience market-data adapter, not a substitute for official filings or licensed exchange data.


## Research-Grade Econometric Hypothesis Workbench

A research package now defines 20 proposed macro-financial and firm-level hypotheses, including regression equations, estimator choices, identification threats, controls, robustness checks, and dissertation methodology scaffolding.

- `docs/14_research/RESEARCH_GRADE_HYPOTHESIS_WORKBENCH.md` — methodology and 20 detailed test plans
- `configs/research_hypotheses.yaml` — machine-readable hypothesis registry
- `research/python/etl_official_sources.py` — starter ETL for World Bank WDI and FRED
- `research/python/eda_profile.py` — descriptive profile, missingness, correlation, plots, ADF/KPSS diagnostics
- `research/r/etl_official_sources.R` — R starter ETL for WDI and FRED
- `research/r/eda_profile.R` — R EDA and unit-root diagnostics

These are starter scripts and research specifications, not evidence that all 20 hypotheses have been estimated. IMF and BIS require dataset-specific SDMX dataflow/dimension discovery; connectors should not guess universal series keys. Keep API credentials in environment variables, retain source/vintage lineage, and do not interpret association as causation without a defensible identification strategy. Run the scripts locally and validate outputs before relying on results.


## Global Pension Funds Research Dataset

- ETL guide: `docs/14_research/GLOBAL_PENSION_FUNDS_ETL.md`
- Python collector: `research/python/top300_pension_funds_etl.py`
- Dependencies: `research/python/requirements-pension-etl.txt`
- Database migration: `database/migrations/003_pension_funds.sql`
- Unit tests: `tests/test_pension_funds_etl.py`

The collector discovers public HTML tables and linked PDFs, preserves source URLs and content hashes, and writes CSV/JSONL plus a source audit log. It is an extensible starter, not a verified claim that 300 funds have already been collected. Currency conversion is intentionally not guessed; source records require review and annual ranking snapshots should be retained.


## CBDC, Payment Rails, and Regulatory Intelligence ETL

- Source registry: `configs/payments_cbdc_sources.yaml`
- Python collector: `research/python/payments_cbdc_etl.py`
- Dependencies: `research/python/requirements-payments-etl.txt`
- ETL design, risk framework, and scraping notes: `docs/14_research/PAYMENTS_CBDC_ETL.md`
- Machine-readable rail taxonomy: `docs/14_research/PAYMENT_RAILS_COMPARISON.json`
- Unit tests: `tests/test_payments_cbdc_etl.py`

The collector captures public source observations, HTML tables, discovered links, source hashes, retrieval timestamps, HTTP metadata, CSV/JSONL outputs, and an optional SQLite store. It is an initial generic collector, not yet a verified full crawl of every CBDC jurisdiction or a source-specific Federal Register/OFAC/Congress.gov API ingestion. See the ETL guide for the implementation boundary and next production steps. The sanctions model is a compliance-review screening framework, not legal advice or a sanctions-evasion tool.


## World Central Bank Intelligence

The dedicated central-bank domain adds an initial institution registry, relational data model, source-coverage tracking, and ingestion specifications:

- `configs/world_central_banks.yaml` — initial worldwide registry of national and regional monetary authorities, international benchmark sources, and target data products
- `database/migrations/004_world_central_bank_intelligence.sql` — PostgreSQL schema for institutions, monetary-union memberships, policy decisions, rates, balance sheets, monetary aggregates, reserves, liquidity operations, publications, forecasts, and source coverage
- `docs/12_global_markets/WORLD_CENTRAL_BANK_INTELLIGENCE.md` — domain architecture, data definitions, analytical methods, quality controls, and dashboard modules
- `docs/12_global_markets/CENTRAL_BANK_INGESTION_MATRIX.md` — source-to-data-product ingestion plan and adapter contract

The registry is an initial starter inventory, not an exhaustive or fully verified census. Validate institutional names, official URLs, jurisdiction relationships, publication coverage, and API terms before production ingestion. Regional monetary authorities must be modeled as serving multiple jurisdictions where applicable. National definitions and units are preserved; BIS and IMF are comparison and validation sources, not silent replacements for national records. Missing data is never interpreted as zero.

Apply migrations in sequence: migration 004 depends on the jurisdiction and market-regulatory foundation in migration 002 and the core metadata/period tables.
