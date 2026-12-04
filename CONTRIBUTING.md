# Como contribuir / Contributing

## Reportar uma divergência

Achou um número que não bate? Abra uma issue com:

1. **O número**: o valor que você obteve e o valor publicado (com o arquivo onde aparece: README, `docs/relatorio.md`, uma tabela de `results/tables/`).
2. **O arquivo e o script**: a tabela CSV e o script que a gera (veja `docs/resultados.md`).
3. **A versão dos dados**: se usou o snapshot do Release v1.0.0 (`make download-release`) ou os arquivos da ANS (`make download`). No segundo caso, rode `make verify-hashes` e cole o resultado: a ANS republica arquivos, e SHA-256 diferente quer dizer edição diferente.
4. **O ambiente**: versão do Python e saída de `pip freeze | grep -i -E "duckdb|pandas|numpy"`.
5. **O que você rodou**: os comandos e a saída de `make check-numbers`.

Diferenças na ordem de grandeza de 1e-15 em `B_pct_glosado_quantis.csv` e na ordem das linhas empatadas de `q4_escala_por_bloco_id.csv` são esperadas entre execuções (`docs/revisao.md`). Use `scripts/compare_tables.py` para comparar por valor.

## Propor mudanças

- Mudanças de código passam por `make lint` e `make test`.
- Nenhuma contribuição pode publicar tabela por município, por plano ou por operadora, identificar prestador ou montar ranking.
- Correções de número entram com a tabela de origem e o script, e atualizam `expected/numbers.json` só se o dado de origem mudar (nova versão).

---

**English.** To report a discrepancy, open an issue with: the number (yours and the published one, and where it appears), the CSV table and script (see `docs/results.md`), the data version (Release v1.0.0 snapshot or ANS files; for the latter, paste the output of `make verify-hashes`), your environment (Python and package versions) and the output of `make check-numbers`. Differences of about 1e-15 in `B_pct_glosado_quantis.csv` and the order of tied rows in `q4_escala_por_bloco_id.csv` are expected between runs. Contributions must not publish tables by municipality, health plan or operator, identify providers, or build rankings.
