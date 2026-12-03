# trader-alerts

Verifica regras de preco contra cotacoes fornecidas pelo usuario. As cotacoes
podem vir de uma exportacao manual do MetaTrader 5 ou de outra fonte validada;
nao ha conexao, polling ou envio de notificacoes externas.

## Entrada

Passe `quotes` como objeto de simbolo para preco e `alerts` como lista com
`symbol`, `condition` (`above` ou `below`) e `target_price`.

```bash
python trader-alerts/alerts.py trader-alerts/exemplo.json
```

O resultado apenas indica se cada regra foi satisfeita pelos precos do arquivo.
Pode haver atraso, diferenca de mercado, spread e variacao cambial.
