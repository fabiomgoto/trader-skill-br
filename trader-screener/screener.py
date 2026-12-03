#!/usr/bin/env python3
"""Filtra ativos por criterios numericos informados pelo usuario."""

import argparse
import json
import math
from pathlib import Path

LIMITS = {
    "max_pe": ("pe", "max"),
    "max_pb": ("pb", "max"),
    "min_roe_percent": ("roe_percent", "min"),
    "max_net_debt_to_ebitda": ("net_debt_to_ebitda", "max"),
}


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


def numeric(value, field):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{field} deve ser um numero finito.")
    return float(value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="arquivo JSON de entrada")
    args = parser.parse_args()
    try:
        data = load_input(args.input)
        criteria = data.get("criteria")
        assets = data.get("assets")
        if not isinstance(criteria, dict) or not criteria:
            raise ValueError("criteria deve ser um objeto nao vazio.")
        if not isinstance(assets, list):
            raise ValueError("assets deve ser uma lista.")
        unknown = set(criteria) - set(LIMITS)
        if unknown:
            raise ValueError(f"Criterios desconhecidos: {', '.join(sorted(unknown))}.")
        limits = {key: numeric(value, key) for key, value in criteria.items()}
        matches = []
        for asset in assets:
            if not isinstance(asset, dict) or not isinstance(asset.get("symbol"), str):
                raise ValueError("Cada ativo deve conter symbol.")
            passed = True
            for criterion, (field, comparison) in LIMITS.items():
                if criterion not in limits:
                    continue
                value = numeric(asset.get(field), f"{asset['symbol']}.{field}")
                limit = limits[criterion]
                passed &= value <= limit if comparison == "max" else value >= limit
            if passed:
                matches.append(asset["symbol"])
        result = {
            "criteria": limits,
            "matched_symbols": matches,
            "matched_count": len(matches),
            "evaluated_count": len(assets),
        }
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
