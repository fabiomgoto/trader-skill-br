# trader-news

Organiza manchetes fornecidas pelo usuario e ordena-as pela quantidade de
termos de interesse encontrados. Nao acessa sites, feeds, CVM ou servicos de
noticias e nao interpreta o impacto financeiro das manchetes.

## Entrada

Passe `watch_terms` (lista de termos) e `items`, cada qual com `headline`,
`source` e `published_at`. A comparacao ignora maiusculas/minusculas.

```bash
python trader-news/news.py trader-news/exemplo.json
```

Pontuacao mede apenas correspondencias textuais. Verifique contexto, autoria,
data e fonte antes de tirar conclusoes.
