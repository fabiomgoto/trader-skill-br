# trader-broker

Compara estimativas de custo mensal usando tabelas de tarifas fornecidas pelo
usuario. Inclua corretagem, mensalidade e outras tarifas que queira considerar.

## Entrada

Informe `orders_per_month` e uma lista `brokers` com `name`,
`brokerage_fee_per_order_brl`, `monthly_platform_fee_brl` e
`other_monthly_fee_brl`.

```bash
python trader-broker/broker.py trader-broker/exemplo.json
```

Os valores nao incluem automaticamente emolumentos/tarifas da B3, impostos,
spread, slippage, custos de custodia ou regras promocionais. Confirme a tabela
vigente diretamente com cada corretora.
