# trader-skill-br

Colecao de 10 skills e utilitarios Python para analise e organizacao de dados
relacionados ao mercado brasileiro (B3, CVM, Receita Federal e MetaTrader 5).
Os scripts usam somente a biblioteca padrao do Python 3.10+ e leem arquivos
locais; nao consultam cotacoes, nao acessam contas e nao enviam ordens.

## Skills

| Pasta | Uso |
| --- | --- |
| `trader-budget` | Organizar fluxo de caixa mensal e capacidade informada para investir |
| `trader-rebalance` | Comparar pesos atuais e alvos de uma carteira |
| `trader-risk` | Estimar tamanho de posicao a partir do risco e do stop |
| `trader-tax` | Estimar IR simplificado informado pelo usuario para DARF 6015 |
| `trader-analyst` | Calcular indicadores a partir de dados fundamentalistas fornecidos |
| `trader-screener` | Filtrar ativos por criterios numericos fornecidos |
| `trader-insiders` | Agregar transacoes de administradores divulgadas em fontes publicas |
| `trader-alerts` | Avaliar regras contra precos informados ou exportados do MT5 |
| `trader-news` | Ordenar manchetes fornecidas por termos de interesse |
| `trader-broker` | Comparar custos informados de corretoras |

Cada pasta contem um `SKILL.md`, um script executavel e `exemplo.json`.

## Requisitos e execucao

Requer Python 3.10 ou superior, sem instalacao de pacotes. Execute da raiz:

```bash
python trader-budget/budget.py trader-budget/exemplo.json
python trader-rebalance/rebalance.py trader-rebalance/exemplo.json
python trader-risk/risk.py trader-risk/exemplo.json
python trader-tax/tax.py trader-tax/exemplo.json
python trader-analyst/analyst.py trader-analyst/exemplo.json
python trader-screener/screener.py trader-screener/exemplo.json
python trader-insiders/insiders.py trader-insiders/exemplo.json
python trader-alerts/alerts.py trader-alerts/exemplo.json
python trader-news/news.py trader-news/exemplo.json
python trader-broker/broker.py trader-broker/exemplo.json
```

Os resultados sao impressos como JSON no terminal. Os exemplos sao ilustrativos,
nao representam dados atuais nem recomendacoes.

## Dados brasileiros e limites

Use dados de fontes oficiais ou de provedores em que confia. Arquivos exportados
do MetaTrader 5 podem servir como entrada depois de serem convertidos para o
formato documentado em cada `SKILL.md`; nenhum script se conecta ao terminal MT5.
Indicadores e estimativas dependem da qualidade e da atualidade dos dados.

O modulo fiscal e apenas uma estimativa didatica: nao substitui apuracao,
orientacao contabil ou consulta a Receita Federal. O codigo DARF 6015 e citado
como referencia para operacoes em bolsa; a eventual isencao de operacoes comuns
com acoes por limite de vendas mensal nao e calculada. Confirme enquadramento,
compensacoes, retencoes, vencimento e regras vigentes antes de pagar ou declarar.

Nenhum modulo constitui recomendacao de investimento, promessa de retorno ou
instrucao para comprar/vender ativos.
