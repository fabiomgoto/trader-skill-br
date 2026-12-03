# trader-analyst

Calcula indicadores fundamentais usando apenas valores fornecidos pelo usuario.
Pode organizar dados de demonstracoes financeiras e cotacoes divulgadas por
empresas listadas na B3; nao busca dados na CVM nem valida periodos contabeis.

## Entrada

O JSON exige `symbol`, receita, lucro liquido, patrimonio, ativos e passivos
circulantes, divida bruta, caixa, preco, acoes em circulacao, LPA e VPA.

```bash
python trader-analyst/analyst.py trader-analyst/exemplo.json
```

Confira unidade, periodo, ajustes e fonte de cada campo. Indicadores isolados
nao medem qualidade, risco ou valor justo e nao sao recomendacao.
