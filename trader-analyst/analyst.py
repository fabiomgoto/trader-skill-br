#!/usr/bin/env python3
"""Calcula indicadores financeiros a partir de valores fornecidos."""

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


def number(data, key, minimum=None):
    value = data.get(key)
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{key} deve ser numerico.")
    if not math.isfinite(value) or (minimum is not None and value < minimum):
        requirement = f"maior ou igual a {minimum}" if minimum is not None else "finito"
        raise ValueError(f"{key} deve ser {requirement}.")
    return float(value)


def ratio(numerator, denominator):
    return round(numerator / denominator, 4) if denominator else None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="arquivo JSON de entrada")
    args = parser.parse_args()
    try:
        data = load_input(args.input)
        symbol = data.get("symbol")
        if not isinstance(symbol, str) or not symbol.strip():
            raise ValueError("symbol deve ser um texto nao vazio.")
        revenue = number(data, "revenue_brl", minimum=0)
        income = number(data, "net_income_brl")
        equity = number(data, "equity_brl")
        assets = number(data, "total_assets_brl", minimum=0)
        current_assets = number(data, "current_assets_brl", minimum=0)
        current_liabilities = number(data, "current_liabilities_brl", minimum=0)
        debt = number(data, "gross_debt_brl", minimum=0)
        cash = number(data, "cash_brl", minimum=0)
        price = number(data, "share_price_brl", minimum=0)
        shares = number(data, "shares_outstanding", minimum=0)
        eps = number(data, "earnings_per_share_brl")
        book_value = number(data, "book_value_per_share_brl")
        result = {
            "symbol": symbol.strip().upper(),
            "net_margin_percent": round(income / revenue * 100, 2) if revenue else None,
            "roe_percent": round(income / equity * 100, 2) if equity else None,
            "roa_percent": round(income / assets * 100, 2) if assets else None,
            "current_ratio": ratio(current_assets, current_liabilities),
            "net_debt_brl": round(debt - cash, 2),
            "market_cap_brl": round(price * shares, 2),
            "price_to_earnings": ratio(price, eps) if eps > 0 else None,
            "price_to_book": ratio(price, book_value) if book_value > 0 else None,
            "notice": "Valores dependem dos dados de entrada e do periodo escolhido.",
        }
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
