#!/usr/bin/env python3
"""Resume transacoes de administradores declaradas em fontes fornecidas."""

import argparse
import json
import math
from collections import defaultdict
from datetime import date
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


def positive_number(value, field):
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
        transactions = data.get("transactions")
        if not isinstance(transactions, list):
            raise ValueError("transactions deve ser uma lista.")
        totals = defaultdict(lambda: {"purchase_brl": 0.0, "sale_brl": 0.0, "count": 0})
        for item in transactions:
            if not isinstance(item, dict):
                raise ValueError("Cada transacao deve ser um objeto.")
            symbol = item.get("symbol")
            if not isinstance(symbol, str) or not symbol.strip():
                raise ValueError("Cada transacao deve conter symbol.")
            for field in ("person", "role", "source"):
                if not isinstance(item.get(field), str) or not item[field].strip():
                    raise ValueError(f"Cada transacao deve conter {field} nao vazio.")
            try:
                date.fromisoformat(item.get("date", ""))
            except (TypeError, ValueError) as exc:
                raise ValueError("date deve estar no formato AAAA-MM-DD.") from exc
            side = item.get("side")
            if side not in ("compra", "venda"):
                raise ValueError(f"side invalido para {symbol}: use compra ou venda.")
            quantity = positive_number(item.get("quantity"), "quantity")
            price = positive_number(item.get("unit_price_brl"), "unit_price_brl")
            key = symbol.strip().upper()
            field = "purchase_brl" if side == "compra" else "sale_brl"
            totals[key][field] += quantity * price
            totals[key]["count"] += 1
        summary = []
        for symbol, values in sorted(totals.items()):
            summary.append({
                "symbol": symbol,
                "transaction_count": values["count"],
                "reported_purchases_brl": round(values["purchase_brl"], 2),
                "reported_sales_brl": round(values["sale_brl"], 2),
                "net_reported_flow_brl": round(values["purchase_brl"] - values["sale_brl"], 2),
            })
        result = {
            "transactions_by_symbol": summary,
            "notice": "Agregacao informativa de registros fornecidos; verifique as fontes.",
        }
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
