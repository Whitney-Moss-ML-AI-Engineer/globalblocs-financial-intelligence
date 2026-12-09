# Central Bank Ingestion Matrix

This matrix defines what GlobalBLOCS should collect. It is a target-state specification; an entry does not mean an adapter has already been implemented.

| Data product | Preferred official source | Typical frequency | Storage target | Key controls |
|---|---|---|---|---|
| Policy decisions | National central bank | Event-driven | policy_decision + publication | Decision date vs effective date |
| Policy and market rates | Central bank statistical portal | Daily/monthly | rate_observation | Rate instrument, tenor, annualization |
| Balance sheet | Central bank statistical bulletin | Weekly/monthly | balance_sheet_observation | Asset/liability side, valuation basis |
| Monetary aggregates | Central bank / national statistics | Monthly | monetary_aggregate_observation | Native M1/M2/M3 definition |
| FX reserves | Central bank / IMF | Monthly | reserve_observation | Currency, valuation and components |
| Gold reserves | Central bank / IMF | Monthly/quarterly | reserve_observation | Quantity vs market value |
| Liquidity operations | Central bank operations pages | Event-driven/monthly | liquidity_operation | Operation, maturity, collateral |
| Forecasts | Monetary policy reports | Quarterly/event-driven | forecast_observation | Forecast vintage and target period |
| Financial stability | Central bank / prudential supervisor | Semiannual/annual | publication + future fact tables | Scope, reporting perimeter |
| Payment statistics | Central bank / payment-system operator | Monthly/annual | future payment fact table | Volume, value, payment instrument |
| CBDC | Central bank project pages | Event-driven | future CBDC project table | Research, pilot, launched, discontinued |
| International comparison | BIS / IMF / ECB | Monthly/quarterly/annual | source-aligned fact tables | Definition and revision differences |

## Adapter implementation sequence

1. Federal Reserve: FRED/Federal Reserve statistical releases and official publications.
2. ECB: ECB Data Portal and official publications.
3. Bank of England: statistical database and official publications.
4. Bank of Japan: time-series database and official publications.
5. Reserve Bank of India: DBIE and official publications.
6. Bank of Canada: Valet API and official publications.
7. Reserve Bank of Australia: statistical tables and official publications.
8. Banco Central do Brasil: SGS/BCB statistical services and official publications.
9. BIS and IMF: international comparison adapters after dataflow/dimension discovery.

This order is a development recommendation, not a ranking of institutional importance.

## Connector contract

Each adapter should implement:
- source metadata and terms
- endpoint and request parameters
- authentication configuration, if required
- pagination and rate limiting
- retry/backoff
- raw immutable payload capture
- schema and metadata discovery
- source-vintage and revision capture
- transformation to canonical fields
- data-quality validation
- run-level lineage and audit log
- unit tests with recorded or synthetic fixtures

Do not hard-code assumed universal series identifiers. Discover each API's datasets, dimensions, filters, units and frequency from its documentation or metadata service.
