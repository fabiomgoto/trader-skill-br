#!/usr/bin/env python3
"""Compara custos estimados a partir de tarifas informadas."""

import argparse
import json
import math
from pathlib import Path


def load_input(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise ValueError(f"Nao foi possivel ler {path}: {exc}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"JSON invalido na linha {exc.lineno}: {exc.msg}") from exc
    if not isinstance(data, dict):
        raise ValueError("A raiz do JSON deve ser um objeto.")
    return data


def number(value, field):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{field} deve ser numerico.")
    if not math.isfinite(value) or value < 0:
        raise ValueError(f"{field} deve ser finito e nao negativo.")
    return float(value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="arquivo JSON de entrada")
    args = parser.parse_args()
    try:
        data = load_input(args.input)
        orders = number(data.get("orders_per_month"), "orders_per_month")
        if not orders.is_integer():
            raise ValueError("orders_per_month deve ser inteiro.")
        brokers = data.get("brokers")
        if not isinstance(brokers, list) or not brokers:
            raise ValueError("brokers deve ser uma lista nao vazia.")
        results = []
        for broker in brokers:
            if not isinstance(broker, dict) or not isinstance(broker.get("name"), str):
                raise ValueError("Cada corretora deve conter name.")
            per_order = number(broker.get("brokerage_fee_per_order_brl"), "brokerage_fee_per_order_brl")
            platform = number(broker.get("monthly_platform_fee_brl"), "monthly_platform_fee_brl")
            other = number(broker.get("other_monthly_fee_brl"), "other_monthly_fee_brl")
            results.append({
                "name": broker["name"],
                "orders_per_month": int(orders),
                "estimated_monthly_cost_brl": round(orders * per_order + platform + other, 2),
            })
        results.sort(key=lambda item: item["estimated_monthly_cost_brl"])
        result = {
            "brokers": results,
            "notice": "Estimativa baseada apenas nas tarifas informadas pelo usuario.",
        }
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
