#!/usr/bin/env python3
"""Compara pesos atuais e alvos de uma carteira informada."""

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


def numeric(value, field, minimum=0):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{field} deve ser numerico.")
    if not math.isfinite(value) or value < minimum:
        raise ValueError(f"{field} deve ser finito e maior ou igual a {minimum}.")
    return float(value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="arquivo JSON de entrada")
    args = parser.parse_args()
    try:
        data = load_input(args.input)
        holdings = data.get("holdings")
        if not isinstance(holdings, list) or not holdings:
            raise ValueError("holdings deve ser uma lista nao vazia.")
        rows = []
        targets = 0.0
        total = 0.0
        for item in holdings:
            if not isinstance(item, dict) or not isinstance(item.get("symbol"), str):
                raise ValueError("Cada holding deve conter symbol.")
            current = numeric(item.get("current_value_brl"), "current_value_brl")
            target = numeric(item.get("target_percent"), "target_percent")
            if target > 100:
                raise ValueError("target_percent nao pode exceder 100.")
            targets += target
            total += current
            rows.append((item["symbol"], current, target))
        if not math.isclose(targets, 100.0, abs_tol=0.01):
            raise ValueError("A soma de target_percent deve ser 100.")
        details = []
        for symbol, current, target in rows:
            target_value = total * target / 100
            details.append({
                "symbol": symbol,
                "current_value_brl": round(current, 2),
                "current_percent": round(current / total * 100, 2) if total else 0,
                "target_percent": round(target, 2),
                "target_value_brl": round(target_value, 2),
                "difference_brl": round(target_value - current, 2),
            })
        result = {
            "currency": "BRL",
            "portfolio_value_brl": round(total, 2),
            "holdings": details,
            "notice": "Diferencas sao informativas e nao representam ordens.",
        }
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
