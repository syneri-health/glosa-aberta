# Changelog

## 1.0.1 (2026-12-03)

Só documentação e comunidade. Nenhum número mudou; os dados continuam no Release v1.0.0.

- Site de documentação em https://syneri-health.github.io/glosa-aberta/ (MkDocs Material, português e inglês).
- README com selos, figura de destaque, "Comece por aqui", sumário e Consulta rápida em DuckDB que lê os parquets do Release.
- Notebook `notebooks/consulta-rapida.ipynb` (abre no Colab), que baixa o snapshot, confere o SHA-256 e reproduz a Consulta rápida.
- Arquivos de comunidade: código de conduta, política de segurança com reporte privado, formulários de issue e modelo de pull request.
- `codemeta.json`; `CITATION.cff` com o endereço do site e versão 1.0.1.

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
