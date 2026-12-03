# trader-rebalance

Compara o valor atual dos ativos com percentuais-alvo definidos pelo usuario.
O resultado mostra desvios em reais, sem converter diferencas em ordens.

## Entrada

Use `holdings`, uma lista de objetos com `symbol`, `current_value_brl` e
`target_percent`. Os percentuais-alvo devem somar 100.

```bash
python trader-rebalance/rebalance.py trader-rebalance/exemplo.json
```

Considere impostos, liquidez, custos, lotes e regras da B3 antes de qualquer
decisao. Rebalanceamento nao e recomendacao de compra ou venda.
