import argparse
import json
import random
from decimal import Decimal, ROUND_HALF_UP

AREA_TIERS = [
    ("HYD-N-01", "METRO"),
    ("HYD-S-02", "METRO"),
    ("RR-U-03", "URBAN"),
    ("MDK-SU-04", "SEMI_URBAN"),
    ("VKB-R-05", "RURAL"),
]

CATEGORIES = [
    (1, "DOM_LT1", "Domestic (Illustrative)", (1.0, 5.0), (10, 45), (500, 1200, 80, 600)),
    (2, "COM_LT2", "Commercial (Illustrative)", (3.0, 20.0), (15, 60), (1500, 2500, 140, 1500)),
    (3, "IND_LT3", "Small Industrial (Illustrative)", (10.0, 50.0), (25, 120), (4000, 5000, 220, 3500)),
]

def money(val: float) -> str:
    return str(Decimal(str(val)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))

def sql_escape(s: str) -> str:
    return s.replace("'", "''")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=20261225)
    parser.add_argument("--consumers", type=int, default=200)
    parser.add_argument("--out", default="backend/src/main/resources/db/migration/R__seed_illustrative_data.sql")
    args = parser.parse_args()

    rng = random.Random(args.seed)
    lines = [
        f"-- AUTO-GENERATED ILLUSTRATIVE SYNTHETIC DATA (seed={args.seed})",
        "-- NO REAL PERSONS, PHONES, ADDRESSES, OR OFFICIAL TARIFFS",
        "BEGIN;",
        "",
        "INSERT INTO tariff_categories (category_id, category_code, category_name, is_illustrative, effective_from)",
        "VALUES",
        "  (1, 'DOM_LT1', 'Domestic (Illustrative)', TRUE, '2026-01-01'),",
        "  (2, 'COM_LT2', 'Commercial (Illustrative)', TRUE, '2026-01-01'),",
        "  (3, 'IND_LT3', 'Small Industrial (Illustrative)', TRUE, '2026-01-01')",
        "ON CONFLICT (category_code) DO NOTHING;",
        "",
    ]

    rule_rows = []
    for cat_id, _, _, _, _, (base, per_kw, per_m, dep) in CATEGORIES:
        for _, tier in AREA_TIERS:
            tier_mult = {"METRO": 1.2, "URBAN": 1.1, "SEMI_URBAN": 1.0, "RURAL": 0.9}[tier]
            for phase in (1, 3):
                phase_mult = 1.0 if phase == 1 else 1.8
                rule_rows.append(
                    f"({cat_id}, 'STD_EST', '{tier}', {phase}, 0, 999, "
                    f"{money(base * tier_mult * phase_mult)}, {money(per_kw * tier_mult)}, "
                    f"{money(per_m * tier_mult)}, {money(dep * phase_mult)}, TRUE, TRUE)"
                )
    lines.append(
        "INSERT INTO pricing_rules (category_id, rule_key, area_tier, phase_count, min_load_kw, max_load_kw, "
        "base_fee_inr, per_kw_fee_inr, per_meter_fee_inr, security_deposit_inr, is_illustrative, active)\nVALUES\n  "
        + ",\n  ".join(rule_rows)
        + "\nON CONFLICT DO NOTHING;\n"
    )

    for i in range(1, args.consumers + 1):
        area_code, tier = rng.choice(AREA_TIERS)
        cat_id, _, _, (min_kw, max_kw), (min_m, max_m), (base, per_kw, per_m, dep) = rng.choice(CATEGORIES)
        phase = 1 if (cat_id == 1 and rng.random() < 0.8) else 3
        load_kw = round(rng.uniform(min_kw, max_kw), 2)
        meters = round(rng.uniform(min_m, max_m), 2)

        tier_mult = {"METRO": 1.2, "URBAN": 1.1, "SEMI_URBAN": 1.0, "RURAL": 0.9}[tier]
        phase_mult = 1.0 if phase == 1 else 1.8

        base_fee = base * tier_mult * phase_mult
        load_fee = load_kw * per_kw * tier_mult
        line_fee = meters * per_m * tier_mult
        deposit = dep * phase_mult
        total = base_fee + load_fee + line_fee + deposit

        ref = f"SYN-CONS-{i:05d}"
        label = f"Demo Consumer #{i:05d}"
        conn_ref = f"SYN-CONN-{i:05d}"
        breakdown = json.dumps({
            "illustrative": True,
            "base_fee_inr": float(money(base_fee)),
            "load_fee_inr": float(money(load_fee)),
            "line_fee_inr": float(money(line_fee)),
            "security_deposit_inr": float(money(deposit)),
        })

        lines.append(
            f"INSERT INTO synthetic_consumers (synthetic_ref, display_label, area_code, area_tier, category_id, is_synthetic) "
            f"VALUES ('{ref}', '{sql_escape(label)}', '{area_code}', '{tier}', {cat_id}, TRUE) "
            f"ON CONFLICT (synthetic_ref) DO NOTHING;"
        )
        lines.append(
            f"INSERT INTO service_connections (consumer_id, connection_ref, phase_count, sanctioned_load_kw, "
            f"service_line_meters, estimated_total_inr, breakdown_json, rules_version, status) "
            f"SELECT consumer_id, '{conn_ref}', {phase}, {load_kw}, {meters}, {money(total)}, "
            f"'{sql_escape(breakdown)}'::jsonb, 'ILLUSTRATIVE_V1', 'ESTIMATED' "
            f"FROM synthetic_consumers WHERE synthetic_ref = '{ref}' "
            f"ON CONFLICT (connection_ref) DO NOTHING;"
        )

    lines.append("\nCOMMIT;")
    with open(args.out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Wrote {args.out} with seed={args.seed}")

if __name__ == "__main__":
    main()
