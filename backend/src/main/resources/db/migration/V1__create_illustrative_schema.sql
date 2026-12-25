CREATE TABLE tariff_categories (
    category_id SERIAL PRIMARY KEY,
    category_code VARCHAR(32) NOT NULL UNIQUE,
    category_name VARCHAR(100) NOT NULL,
    is_illustrative BOOLEAN NOT NULL DEFAULT TRUE,
    effective_from DATE NOT NULL,
    effective_to DATE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE pricing_rules (
    rule_id SERIAL PRIMARY KEY,
    category_id INT NOT NULL REFERENCES tariff_categories(category_id),
    rule_key VARCHAR(64) NOT NULL,
    area_tier VARCHAR(32) NOT NULL CHECK (area_tier IN ('METRO', 'URBAN', 'SEMI_URBAN', 'RURAL')),
    phase_count SMALLINT NOT NULL CHECK (phase_count IN (1, 3)),
    min_load_kw NUMERIC(8,2) NOT NULL DEFAULT 0,
    max_load_kw NUMERIC(8,2),
    base_fee_inr NUMERIC(12,2) NOT NULL DEFAULT 0,
    per_kw_fee_inr NUMERIC(12,2) NOT NULL DEFAULT 0,
    per_meter_fee_inr NUMERIC(12,2) NOT NULL DEFAULT 0,
    security_deposit_inr NUMERIC(12,2) NOT NULL DEFAULT 0,
    is_illustrative BOOLEAN NOT NULL DEFAULT TRUE,
    active BOOLEAN NOT NULL DEFAULT TRUE,
    UNIQUE (category_id, rule_key, area_tier, phase_count, min_load_kw)
);

CREATE TABLE synthetic_consumers (
    consumer_id BIGSERIAL PRIMARY KEY,
    synthetic_ref VARCHAR(32) NOT NULL UNIQUE,
    display_label VARCHAR(100) NOT NULL,
    area_code VARCHAR(32) NOT NULL,
    area_tier VARCHAR(32) NOT NULL CHECK (area_tier IN ('METRO', 'URBAN', 'SEMI_URBAN', 'RURAL')),
    category_id INT NOT NULL REFERENCES tariff_categories(category_id),
    is_synthetic BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE service_connections (
    connection_id BIGSERIAL PRIMARY KEY,
    consumer_id BIGINT NOT NULL REFERENCES synthetic_consumers(consumer_id) ON DELETE CASCADE,
    connection_ref VARCHAR(32) NOT NULL UNIQUE,
    phase_count SMALLINT NOT NULL CHECK (phase_count IN (1, 3)),
    sanctioned_load_kw NUMERIC(8,2) NOT NULL CHECK (sanctioned_load_kw > 0),
    service_line_meters NUMERIC(8,2) NOT NULL CHECK (service_line_meters >= 0),
    estimated_total_inr NUMERIC(12,2) NOT NULL CHECK (estimated_total_inr >= 0),
    breakdown_json JSONB NOT NULL,
    rules_version VARCHAR(32) NOT NULL DEFAULT 'ILLUSTRATIVE_V1',
    status VARCHAR(24) NOT NULL DEFAULT 'ESTIMATED',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_consumers_area_cat ON synthetic_consumers(area_code, category_id);
CREATE INDEX idx_connections_consumer ON service_connections(consumer_id);
CREATE INDEX idx_rules_lookup ON pricing_rules(category_id, area_tier, phase_count, active);
