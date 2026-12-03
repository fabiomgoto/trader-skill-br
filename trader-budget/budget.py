#!/usr/bin/env python3
"""Resume um orcamento mensal informado pelo usuario."""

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


def number(data, key, minimum=0):
    value = data.get(key)
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{key} deve ser numerico.")
    if not math.isfinite(value) or value < minimum:
        raise ValueError(f"{key} deve ser finito e maior ou igual a {minimum}.")
    return float(value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="arquivo JSON de entrada")
    args = parser.parse_args()
    try:
        data = load_input(args.input)
        income = number(data, "monthly_net_income_brl")
        fixed = number(data, "fixed_expenses_brl")
        variable = number(data, "variable_expenses_brl")
        percent = number(data, "investment_percent")
        target_months = number(data, "emergency_fund_target_months")
        fund = number(data, "emergency_fund_current_brl")
        if percent > 100:
            raise ValueError("investment_percent deve estar entre 0 e 100.")
        monthly_costs = fixed + variable
        surplus = income - monthly_costs
        target_fund = monthly_costs * target_months
        result = {
            "currency": "BRL",
            "monthly_net_income_brl": round(income, 2),
            "monthly_expenses_brl": round(monthly_costs, 2),
            "surplus_after_expenses_brl": round(surplus, 2),
            "planned_investment_brl": round(max(surplus, 0) * percent / 100, 2),
            "emergency_fund_target_brl": round(target_fund, 2),
            "emergency_fund_gap_brl": round(max(target_fund - fund, 0), 2),
        }
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
