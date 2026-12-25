# Schema Diagram (Illustrative)

```mermaid
erDiagram
    TARIFF_CATEGORIES ||--o{ PRICING_RULES : has
    TARIFF_CATEGORIES ||--o{ SYNTHETIC_CONSUMERS : classifies
    SYNTHETIC_CONSUMERS ||--o{ SERVICE_CONNECTIONS : requests

    TARIFF_CATEGORIES {
        int category_id PK
        string category_code UK
        string category_name
        bool is_illustrative
    }
    PRICING_RULES {
        int rule_id PK
        int category_id FK
        string area_tier
        smallint phase_count
        numeric base_fee_inr
        numeric per_kw_fee_inr
        numeric per_meter_fee_inr
    }
    SYNTHETIC_CONSUMERS {
        bigint consumer_id PK
        string synthetic_ref UK
        string area_code
        string area_tier
        int category_id FK
        bool is_synthetic
    }
    SERVICE_CONNECTIONS {
        bigint connection_id PK
        bigint consumer_id FK
        smallint phase_count
        numeric sanctioned_load_kw
        numeric service_line_meters
        numeric estimated_total_inr
        jsonb breakdown_json
    }
```
