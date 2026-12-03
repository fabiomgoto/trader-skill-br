#!/usr/bin/env python3
"""Avalia regras de preco usando cotacoes fornecidas pelo usuario."""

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


def price(value, field):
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
        quotes = data.get("quotes")
        alerts = data.get("alerts")
        if not isinstance(quotes, dict) or not isinstance(alerts, list):
            raise ValueError("quotes deve ser um objeto e alerts uma lista.")
        checked_quotes = {symbol: price(value, f"quotes.{symbol}") for symbol, value in quotes.items()}
        results = []
        for item in alerts:
            if not isinstance(item, dict) or not isinstance(item.get("symbol"), str):
                raise ValueError("Cada alerta deve conter symbol.")
            symbol = item["symbol"]
            if symbol not in checked_quotes:
                raise ValueError(f"Nao ha cotacao informada para {symbol}.")
            condition = item.get("condition")
            if condition not in ("above", "below"):
                raise ValueError(f"condition invalida para {symbol}: use above ou below.")
            target = price(item.get("target_price"), "target_price")
            current = checked_quotes[symbol]
            triggered = current >= target if condition == "above" else current <= target
            results.append({
                "symbol": symbol,
                "current_price": current,
                "condition": condition,
                "target_price": target,
                "triggered": triggered,
            })
        result = {"alerts": results, "notice": "Cotacoes sao as informadas no arquivo."}
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
