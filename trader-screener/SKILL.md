# trader-screener

Filtra uma lista de ativos pelos limites numericos definidos pelo usuario.
Recebe indicadores ja calculados, por exemplo a partir de demonstrativos de
companhias listadas na B3; nao consulta nem recomenda ativos.

## Entrada

`assets` e uma lista com `symbol`, `pe`, `pb`, `roe_percent` e
`net_debt_to_ebitda`. `criteria` aceita limites opcionais `max_pe`, `max_pb`,
`min_roe_percent` e `max_net_debt_to_ebitda`.

```bash
python trader-screener/screener.py trader-screener/exemplo.json
```

Os criterios sao filtros mecanicos, nao uma avaliacao de adequacao, liquidez,
risco ou qualidade dos dados.
