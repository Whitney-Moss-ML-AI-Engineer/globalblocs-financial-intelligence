# World Central Bank Intelligence

## Purpose

The World Central Bank Intelligence domain provides a country-by-country and monetary-union view of central-bank institutions, monetary policy, balance sheets, reserves, liquidity operations, monetary aggregates, payment systems, financial stability and official publications.

It is a dedicated domain that connects to GlobalBLOCS Economic Cycle, Banking System, Credit Markets, International Finance, Monetary Policy, Foreign Exchange, Payments/CBDC and Risk & Compliance modules.

## Institution registry

The starter institution registry is `configs/world_central_banks.yaml`. It includes national institutions and selected regional monetary authorities. It is intentionally labeled a starter registry, not a complete or fully verified census of every jurisdiction. Before production ingestion, validate each official URL, legal name, jurisdiction identifier, monetary-area membership, publication catalogue and data-access method.

Regional institutions must not be modeled as if they belong to only one country. Use `central_bank.institution_jurisdiction` to represent monetary-union members and effective dates. The ECB, BCEAO, BEAC and ECCB require this relationship model.

## Analytical coverage

### 1. Monetary policy
- Policy target rates and other policy instruments
- Decision dates and effective dates
- Rate changes in basis points
- Meeting statements, minutes, votes and press conferences
- Inflation targets and monetary-policy frameworks
- Central-bank forecasts and forecast vintages

### 2. Central-bank balance sheets
- Assets, liabilities, capital and memorandum items
- Government securities and other securities
- Loans to banks and other counterparties
- Foreign assets and reserve assets
- Currency in circulation and bank reserves
- Valuation and consolidation basis

### 3. Money and credit
- Monetary base and national M1/M2/M3 definitions
- Bank credit and deposits
- Reserve balances and reserve requirements
- Credit to households, firms and government
- Growth rates with the original calculation basis retained

### 4. International reserves
- Foreign currency assets
- Monetary gold
- Special Drawing Rights
- IMF reserve position
- Other reserve assets
- Valuation, currency, quantity and reporting basis

### 5. Liquidity and market operations
- Repo and reverse repo operations
- Standing lending/deposit facilities
- Emergency liquidity assistance where publicly disclosed
- Asset purchases and sales
- Maturity, collateral, counterparty scope and rates

### 6. Financial stability and supervision
- Capital and liquidity ratios
- Asset quality and nonperforming loans
- Stress tests and systemic-risk assessments
- Macroprudential policy
- Supervisory responsibilities and institutional boundaries

### 7. Payments and digital currency
- RTGS and interbank settlement
- Clearing and payment volumes/values
- Retail and wholesale payment infrastructure
- CBDC research, pilots, launch status and design documents

## International comparison sources

- BIS: https://www.bis.org/statistics/
- IMF Data: https://data.imf.org/
- ECB Data Portal: https://data.ecb.europa.eu/
- FSB: https://www.fsb.org/
- Basel Committee: https://www.bis.org/bcbs/

National central-bank publications remain the primary source for national policy decisions and detailed local statistical definitions. BIS and IMF series are valuable for international comparison, but may have different reporting periods, definitions, revisions and coverage.

## Database implementation

Migration: `database/migrations/004_world_central_bank_intelligence.sql`

The migration creates:
- `central_bank.institution`
- `central_bank.institution_jurisdiction`
- `central_bank.source_coverage`
- `central_bank.policy_decision`
- `central_bank.rate_observation`
- `central_bank.balance_sheet_observation`
- `central_bank.monetary_aggregate_observation`
- `central_bank.reserve_observation`
- `central_bank.liquidity_operation`
- `central_bank.publication`
- `central_bank.forecast_observation`

The model preserves source-variable names/codes, native units, valuation basis, reporting basis, source record identifiers, source URLs and retrieval timestamps. Forecasts retain their vintage; do not overwrite prior forecast vintages with revised forecasts.

## Source coverage states

Use these exact states:
- `available`
- `partial`
- `not_published`
- `licensed_required`
- `restricted`
- `discontinued`
- `not_yet_assessed`

A missing value is not zero. A source not yet assessed must not be labeled unavailable. A restricted or licensed dataset must not be scraped or accessed without authorization.

## Ingestion and quality controls

For each source run, retain:
- ingestion run ID
- institution and jurisdiction IDs
- source and dataset identifiers
- source URL and request parameters
- retrieval timestamp
- publication date and reference period
- source release/vintage
- original variable code/name/definition
- native unit and currency
- schema fingerprint and content hash
- record count and validation status
- transformation version and destination

Quality gates:
1. Validate institution and jurisdiction mapping.
2. Validate dates, reporting frequency and period labels.
3. Preserve original variable and unit metadata.
4. Check duplicate records and revisions.
5. Check numeric coercion and unexpected sign/range changes.
6. Reconcile totals where the source provides them.
7. Record missingness and source coverage explicitly.
8. Do not combine nominal, real, seasonally adjusted or unadjusted series without an explicit transformation.

## Six analytical methods

Apply the six GlobalBLOCS methods to each suitable dataset:
1. Descriptive — what happened?
2. Exploratory — what patterns or anomalies appear?
3. Inferential — what can be inferred, with uncertainty?
4. Predictive — what may happen next?
5. Causal — what effect did a policy or shock have, under stated identification assumptions?
6. Mechanistic — through what transmission channels did the effect occur?

For time-series forecasting and evaluation, use chronological splits and point-in-time data. For causal analysis, distinguish association from causation and document identification assumptions, confounders, treatment timing and robustness tests.

## Dashboard modules

1. World central-bank map and institution directory
2. Global policy-rate comparison and decision calendar
3. Inflation target versus realized inflation
4. Balance-sheet size and composition
5. Monetary aggregates and credit growth
6. Foreign-exchange and gold reserves
7. Liquidity facilities and asset-purchase programs
8. Financial-stability reports and banking indicators
9. Payment systems and CBDC tracker
10. Publication search, source coverage and data quality

## Production boundary

The registry and schema are foundations, not proof that every institution has an operational API connector. Implement adapters one source at a time after reviewing the official API documentation, terms, rate limits, authentication requirements, data definitions and revision policy. Do not infer a universal SDMX endpoint or series key across central banks.
