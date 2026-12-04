# Changelog

## 1.0.0 (2026-12-04)

Primeira versão pública.

- Estudo completo sobre glosa no TISS hospitalar aberto da ANS, eventos de 2025, arquivos republicados em 09/11/2026: relatório, método, limites, revisão, leitura adversarial e definições, em português e inglês.
- Código de coleta, conversão, análise (A a H) e figuras, sem caminhos absolutos, com dados em `GLOSA_DATA_DIR`.
- 62 tabelas e 5 figuras em `results/`.
- `manifest/MANIFESTO.csv` com URL, data do servidor e SHA-256 dos 972 zips e das demais fontes.
- Snapshot dos parquets convertidos no GitHub Release v1.0.0 (`data/SHA256SUMS`) e `scripts/download.py` com as duas fontes (ANS ou snapshot).
- `expected/numbers.json` com 33 números principais e `scripts/check_numbers.py`, que confere tabela, recálculo à parte e texto.
- Testes rápidos com dados sintéticos e CI com ruff e pytest.
- Estatísticas do PDA 057 suprimidas nos recortes com menos de 3 operadoras (`docs/limites.md`, item 31a).
