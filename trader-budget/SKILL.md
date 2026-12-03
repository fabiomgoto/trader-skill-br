# trader-budget

Organiza um resumo mensal de fluxo de caixa em reais. Use `budget.py` para
calcular saldo apos despesas, valor planejado a partir de um percentual informado
e distancia ate a meta de reserva de emergencia.

## Entrada

Passe um JSON com `monthly_net_income_brl`, `fixed_expenses_brl`,
`variable_expenses_brl`, `investment_percent`, `emergency_fund_target_months`
e `emergency_fund_current_brl`. Todos os valores monetarios sao em BRL.

```bash
python trader-budget/budget.py trader-budget/exemplo.json
```

O calculo nao escolhe investimentos nem define uma meta adequada ao usuario.
Trate os valores como planejamento, nao como aconselhamento financeiro.
