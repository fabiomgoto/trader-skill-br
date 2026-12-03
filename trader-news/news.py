#!/usr/bin/env python3
"""Ordena manchetes fornecidas por correspondencias com termos de interesse."""

import argparse
import json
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="arquivo JSON de entrada")
    args = parser.parse_args()
    try:
        data = load_input(args.input)
        terms = data.get("watch_terms")
        items = data.get("items")
        if not isinstance(terms, list) or not all(isinstance(term, str) for term in terms):
            raise ValueError("watch_terms deve ser uma lista de textos.")
        if not isinstance(items, list):
            raise ValueError("items deve ser uma lista.")
        results = []
        for item in items:
            if not isinstance(item, dict) or not isinstance(item.get("headline"), str):
                raise ValueError("Cada item deve conter headline.")
            headline = item["headline"]
            if not headline.strip():
                raise ValueError("headline nao pode estar vazia.")
            for field in ("source", "published_at"):
                if not isinstance(item.get(field), str) or not item[field].strip():
                    raise ValueError(f"Cada item deve conter {field} nao vazio.")
            matches = sorted({term for term in terms if term and term.casefold() in headline.casefold()})
            results.append({
                "headline": headline,
                "source": item.get("source"),
                "published_at": item.get("published_at"),
                "matched_terms": matches,
                "relevance_score": len(matches),
            })
        results.sort(key=lambda item: (-item["relevance_score"], item["published_at"] or ""))
        result = {
            "items": results,
            "notice": "Pontuacao textual nao avalia veracidade ou impacto financeiro.",
        }
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
