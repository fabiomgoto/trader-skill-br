#!/usr/bin/env python3
"""Calcula tamanho indicativo de posicao a partir do risco e do stop."""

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
        equity = number(data, "equity_brl")
        percent = number(data, "risk_percent")
        entry = number(data, "entry_price")
        stop = number(data, "stop_price")
        point_value = number(data, "point_value_brl_per_unit")
        step = number(data, "quantity_step")
        if percent > 100:
            raise ValueError("risk_percent deve estar entre 0 e 100.")
        if point_value == 0 or step == 0:
            raise ValueError("point_value_brl_per_unit e quantity_step devem ser maiores que zero.")
        distance = abs(entry - stop)
        if distance == 0:
            raise ValueError("entry_price e stop_price nao podem ser iguais.")
        budget = equity * percent / 100
        per_unit = distance * point_value
        raw_quantity = budget / per_unit
        quantity = math.floor((raw_quantity + 1e-12) / step) * step
        result = {
            "currency": "BRL",
            "risk_budget_brl": round(budget, 2),
            "stop_distance": round(distance, 8),
            "risk_per_unit_brl": round(per_unit, 8),
            "max_quantity_by_step": round(quantity, 8),
            "estimated_loss_at_stop_brl": round(quantity * per_unit, 2),
            "notice": "Estimativa sem slippage, gaps, taxas ou conversao cambial.",
        }
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
