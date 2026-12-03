# trader-insiders

Agrega registros de transacoes de administradores e pessoas vinculadas,
conforme divulgacoes publicas fornecidas pelo usuario (por exemplo, comunicados
de companhias abertas e documentos da CVM).

## Entrada

Cada item em `transactions` deve conter `symbol`, `person`, `role`, `date`,
`side` (`compra` ou `venda`), `quantity`, `unit_price_brl` e `source`.

```bash
python trader-insiders/insiders.py trader-insiders/exemplo.json
```

Confira a fonte e a data de divulgacao. Transacoes declaradas nao indicam
necessariamente a opiniao do administrador nem antecipam o desempenho do ativo.
