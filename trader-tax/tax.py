#!/usr/bin/env python3
"""Estima IR simplificado sobre ganho tributavel informado pelo usuario."""

import argparse
import json
import math
import re
from pathlib import Path

RATES = {"swing_stock": 0.15, "day_trade_stock": 0.20, "fii": 0.20}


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
    if not math.isfinite(value) or (minimum is not None and value < minimum):
        requirement = f"maior ou igual a {minimum}" if minimum is not None else "finito"
        raise ValueError(f"{key} deve ser {requirement}.")
    return float(value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="arquivo JSON de entrada")
    args = parser.parse_args()
    try:
        data = load_input(args.input)
        month = data.get("reference_month")
        if not isinstance(month, str) or not re.fullmatch(r"\d{4}-(0[1-9]|1[0-2])", month):
            raise ValueError("reference_month deve estar no formato AAAA-MM.")
        operation = data.get("operation_type")
        if not isinstance(operation, str) or operation not in RATES:
            raise ValueError(f"operation_type deve ser um destes: {', '.join(RATES)}.")
        gain = number(data, "net_taxable_gain_brl", minimum=None)
        credit = number(data, "irrf_credit_brl")
        gross_tax = max(gain, 0) * RATES[operation]
        payable = max(gross_tax - credit, 0)
        result = {
            "reference_month": month,
            "operation_type": operation,
            "assumed_rate_percent": RATES[operation] * 100,
            "net_taxable_gain_brl": round(gain, 2),
            "estimated_tax_brl": round(gross_tax, 2),
            "irrf_credit_brl": round(credit, 2),
            "estimated_darf_6015_brl": round(payable, 2),
            "excess_irrf_credit_brl": round(max(credit - gross_tax, 0), 2),
            "notice": "Estimativa simplificada; confirme enquadramento e regras vigentes.",
        }
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
