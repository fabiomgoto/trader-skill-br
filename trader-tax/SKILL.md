# trader-tax

Faz uma estimativa didatica de IR sobre ganho liquido tributavel informado pelo
usuario em operacoes de bolsa e apresenta o valor estimado para DARF 6015.

## Entrada

Informe `reference_month` (AAAA-MM), `operation_type` (`swing_stock`,
`day_trade_stock` ou `fii`), `net_taxable_gain_brl` e `irrf_credit_brl`.
O ganho deve estar previamente apurado pelo usuario; prejuizos, isencoes e
compensacoes nao sao calculados por este utilitario. A eventual isencao de
operacoes comuns com acoes por limite de vendas mensal tambem nao e avaliada.

```bash
python trader-tax/tax.py trader-tax/exemplo.json
```

Estimativa simplificada: 15% para operacao comum com acoes, 20% para day trade
com acoes e 20% para ganho com FII. Confirme regras vigentes, aplicabilidade do
DARF 6015, IRRF, compensacoes, prazo e declaracao com a Receita Federal ou
profissional contabil. Nao use o resultado isoladamente para recolher imposto.
