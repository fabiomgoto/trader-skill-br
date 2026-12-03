# trader-risk

Estima a quantidade maxima de unidades para um risco percentual e uma distancia
de stop informados. Pode apoiar conferencias de operacoes planejadas na B3 ou
com simbolos exportados do MetaTrader 5; nao se conecta ao MT5.

## Entrada

Informe `equity_brl`, `risk_percent`, `entry_price`, `stop_price`,
`point_value_brl_per_unit` e `quantity_step`. O valor por ponto deve refletir
contrato, moeda de conversao e tamanho do lote do instrumento.

```bash
python trader-risk/risk.py trader-risk/exemplo.json
```

Slippage, gaps, corretagem, emolumentos e mudancas cambiais podem elevar a perda
real. A estimativa nao garante o risco maximo nem recomenda uma operacao.
