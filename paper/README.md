# Relatório técnico

`glosa-aberta_relatorio-tecnico_v1.0.pdf`: relatório técnico com estrutura de artigo científico (12 páginas, A4), versão 1.0, de 04/12/2026. Não passou por revisão por pares. DOI reservado no Zenodo: [10.5281/zenodo.24810890](https://doi.org/10.5281/zenodo.24810890), que resolve depois da publicação do registro.

O texto reorganiza `docs/relatorio.md` e os demais documentos, sem números novos. Todo número bate com `expected/numbers.json` e com as tabelas de `results/tables/`.

## Como gerar o PDF

Fonte em Typst (`relatorio-tecnico.typ`), compilado com o Typst que acompanha o [Quarto](https://quarto.org) 1.11:

```bash
make paper
# ou
quarto typst compile --root . --font-path paper/fonts paper/relatorio-tecnico.typ paper/glosa-aberta_relatorio-tecnico_v1.0.pdf
```

Fontes: Montserrat nos títulos (em `fonts/`, licença SIL Open Font License, `fonts/OFL-Montserrat.txt`) e Libertinus Serif no corpo (embutida no Typst). Referências no padrão Vancouver, numeradas pela ordem de citação.

Licença do relatório: CC BY 4.0.
