-- GlobalBLOCS World Central Bank Intelligence
-- Depends on migration 002_global_markets_regulatory.sql.
-- Preserve source definitions, units, reporting periods and publication vintages.

CREATE SCHEMA IF NOT EXISTS central_bank;

CREATE TABLE IF NOT EXISTS central_bank.institution (
    central_bank_id BIGSERIAL PRIMARY KEY,
    institution_code TEXT NOT NULL UNIQUE,
    jurisdiction_id BIGINT REFERENCES core.jurisdiction(jurisdiction_id),
    institution_name TEXT NOT NULL,
    short_name TEXT,
    institution_type TEXT NOT NULL DEFAULT 'national_central_bank',
    region TEXT,
    official_url TEXT,
    statistics_url TEXT,
    currency_code CHAR(3),
    monetary_area TEXT,
    operating_status TEXT NOT NULL DEFAULT 'active',
    source_verified_at TIMESTAMPTZ,
    source_notes TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- Regional monetary authorities may serve multiple jurisdictions.
CREATE TABLE IF NOT EXISTS central_bank.institution_jurisdiction (
    central_bank_id BIGINT NOT NULL REFERENCES central_bank.institution(central_bank_id) ON DELETE CASCADE,
    jurisdiction_id BIGINT NOT NULL REFERENCES core.jurisdiction(jurisdiction_id),
    relationship_type TEXT NOT NULL DEFAULT 'monetary_union_member',
    effective_from DATE,
    effective_to DATE,
    PRIMARY KEY (central_bank_id, jurisdiction_id, relationship_type)
);

CREATE TABLE IF NOT EXISTS central_bank.source_coverage (
    coverage_id BIGSERIAL PRIMARY KEY,
    central_bank_id BIGINT NOT NULL REFERENCES central_bank.institution(central_bank_id),
    data_product TEXT NOT NULL,
    availability_status TEXT NOT NULL CHECK (
        availability_status IN (
            'available','partial','not_published','licensed_required',
            'restricted','discontinued','not_yet_assessed'
        )
    ),
    native_frequency TEXT,
    native_unit TEXT,
    access_method TEXT,
    endpoint_or_landing_url TEXT,
    coverage_start DATE,
    coverage_end DATE,
    last_checked_at TIMESTAMPTZ,
    notes TEXT,
    UNIQUE (central_bank_id, data_product)
);

CREATE TABLE IF NOT EXISTS central_bank.policy_decision (
    decision_id BIGSERIAL PRIMARY KEY,
    central_bank_id BIGINT NOT NULL REFERENCES central_bank.institution(central_bank_id),
    decision_date DATE NOT NULL,
    effective_date DATE,
    policy_instrument_name TEXT NOT NULL,
    policy_rate NUMERIC(18,8),
    previous_rate NUMERIC(18,8),
    rate_change_basis_points NUMERIC(12,4),
    decision_direction TEXT,
    decision_summary TEXT,
    vote_summary TEXT,
    source_dataset_id BIGINT REFERENCES metadata.dataset(dataset_id),
    source_record_id TEXT,
    source_url TEXT NOT NULL,
    source_document_date DATE,
    retrieved_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    UNIQUE (central_bank_id, decision_date, policy_instrument_name)
);

CREATE TABLE IF NOT EXISTS central_bank.rate_observation (
    rate_observation_id BIGSERIAL PRIMARY KEY,
    central_bank_id BIGINT NOT NULL REFERENCES central_bank.institution(central_bank_id),
    period_id BIGINT REFERENCES core.period(period_id),
    observation_date DATE,
    rate_name TEXT NOT NULL,
    rate_type TEXT,
    rate_value NUMERIC(18,8),
    unit TEXT NOT NULL DEFAULT 'percent_per_annum',
    tenor TEXT,
    is_policy_rate BOOLEAN NOT NULL DEFAULT FALSE,
    source_dataset_id BIGINT REFERENCES metadata.dataset(dataset_id),
    source_record_id TEXT,
    source_url TEXT,
    retrieved_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS central_bank.balance_sheet_observation (
    balance_sheet_observation_id BIGSERIAL PRIMARY KEY,
    central_bank_id BIGINT NOT NULL REFERENCES central_bank.institution(central_bank_id),
    period_id BIGINT REFERENCES core.period(period_id),
    observation_date DATE,
    reporting_category TEXT NOT NULL,
    side TEXT NOT NULL CHECK (side IN ('asset','liability','capital','memorandum','other')),
    amount NUMERIC(28,8),
    currency_code CHAR(3),
    unit_multiplier NUMERIC(20,8) DEFAULT 1,
    valuation_basis TEXT,
    consolidation_basis TEXT,
    source_variable_code TEXT,
    source_variable_name TEXT,
    source_dataset_id BIGINT REFERENCES metadata.dataset(dataset_id),
    source_record_id TEXT,
    source_url TEXT,
    retrieved_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS central_bank.monetary_aggregate_observation (
    monetary_observation_id BIGSERIAL PRIMARY KEY,
    central_bank_id BIGINT NOT NULL REFERENCES central_bank.institution(central_bank_id),
    period_id BIGINT REFERENCES core.period(period_id),
    observation_date DATE,
    aggregate_name TEXT NOT NULL,
    aggregate_definition TEXT,
    amount NUMERIC(28,8),
    currency_code CHAR(3),
    unit_multiplier NUMERIC(20,8) DEFAULT 1,
    seasonal_adjustment TEXT,
    growth_rate NUMERIC(18,8),
    growth_basis TEXT,
    source_variable_code TEXT,
    source_variable_name TEXT,
    source_dataset_id BIGINT REFERENCES metadata.dataset(dataset_id),
    source_record_id TEXT,
    source_url TEXT,
    retrieved_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS central_bank.reserve_observation (
    reserve_observation_id BIGSERIAL PRIMARY KEY,
    central_bank_id BIGINT NOT NULL REFERENCES central_bank.institution(central_bank_id),
    period_id BIGINT REFERENCES core.period(period_id),
    observation_date DATE,
    reserve_component TEXT NOT NULL,
    amount NUMERIC(28,8),
    currency_code CHAR(3),
    quantity NUMERIC(28,8),
    quantity_unit TEXT,
    valuation_basis TEXT,
    source_variable_code TEXT,
    source_variable_name TEXT,
    source_dataset_id BIGINT REFERENCES metadata.dataset(dataset_id),
    source_record_id TEXT,
    source_url TEXT,
    retrieved_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS central_bank.liquidity_operation (
    operation_id BIGSERIAL PRIMARY KEY,
    central_bank_id BIGINT NOT NULL REFERENCES central_bank.institution(central_bank_id),
    announcement_date DATE,
    operation_date DATE,
    maturity_date DATE,
    operation_type TEXT NOT NULL,
    facility_name TEXT,
    amount NUMERIC(28,8),
    currency_code CHAR(3),
    interest_rate NUMERIC(18,8),
    tenor TEXT,
    counterparty_scope TEXT,
    collateral_description TEXT,
    source_dataset_id BIGINT REFERENCES metadata.dataset(dataset_id),
    source_record_id TEXT,
    source_url TEXT,
    retrieved_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS central_bank.publication (
    publication_id BIGSERIAL PRIMARY KEY,
    central_bank_id BIGINT NOT NULL REFERENCES central_bank.institution(central_bank_id),
    publication_type TEXT NOT NULL,
    title TEXT NOT NULL,
    publication_date DATE,
    reference_period_start DATE,
    reference_period_end DATE,
    language_code TEXT,
    document_url TEXT NOT NULL,
    source_record_id TEXT,
    content_hash TEXT,
    retrieved_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS central_bank.forecast_observation (
    forecast_id BIGSERIAL PRIMARY KEY,
    central_bank_id BIGINT NOT NULL REFERENCES central_bank.institution(central_bank_id),
    publication_id BIGINT REFERENCES central_bank.publication(publication_id),
    forecast_variable TEXT NOT NULL,
    target_period TEXT NOT NULL,
    forecast_value NUMERIC(28,8),
    unit TEXT,
    scenario TEXT,
    forecast_vintage DATE,
    source_variable_name TEXT,
    source_url TEXT,
    retrieved_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS ix_cb_policy_date
    ON central_bank.policy_decision(central_bank_id, decision_date DESC);
CREATE INDEX IF NOT EXISTS ix_cb_rate_date
    ON central_bank.rate_observation(central_bank_id, observation_date DESC);
CREATE INDEX IF NOT EXISTS ix_cb_balance_date
    ON central_bank.balance_sheet_observation(central_bank_id, observation_date DESC);
CREATE INDEX IF NOT EXISTS ix_cb_money_date
    ON central_bank.monetary_aggregate_observation(central_bank_id, observation_date DESC);
CREATE INDEX IF NOT EXISTS ix_cb_reserve_date
    ON central_bank.reserve_observation(central_bank_id, observation_date DESC);
CREATE INDEX IF NOT EXISTS ix_cb_coverage_status
    ON central_bank.source_coverage(availability_status, data_product);

COMMENT ON SCHEMA central_bank IS
    'Central-bank institutions, monetary policy, balance sheets, reserves, liquidity, publications and source coverage.';
