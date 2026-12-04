# Uso: make setup && make download-release && make analyze figures && make check-numbers
# Dados em GLOSA_DATA_DIR (padrão ./data). Veja README.md.
SHELL := /bin/bash
PY ?= $(if $(wildcard .venv/bin/python),.venv/bin/python,python3)
export GLOSA_DATA_DIR ?= $(CURDIR)/data

ANALYSES := 01_qualidade_escala 10_A_reconciliacao 11_B_glosa_eventos 12_D_sensibilidade 13_E_pda057 \
            14_G_item5_cnes 15_H_clinicas 16_D_limiares 20_C_abc 21_C_rotulos

.PHONY: setup download download-release download-zenodo verify-hashes verify-release convert profile analyze figures \
        check-numbers recalculate paper test lint all reproduce clean-tmp

setup:                ## cria .venv com as versões fixadas
	python3 -m venv .venv
	.venv/bin/pip install -r requirements-dev.txt

download:             ## baixa os 972 zips, o dicionário e o PDA 057 da ANS (pode ter mudado) e confere SHA-256
	$(PY) scripts/download.py --source ans

download-release:     ## baixa o snapshot dos parquets (reprodução exata) e o PDA 057 da ANS
	$(PY) scripts/download.py --source release
	$(PY) scripts/download.py --source ans --only ans_pda057

download-zenodo:      ## o mesmo snapshot pelo Zenodo (DOI 10.5281/zenodo.24808940), depois de publicado
	$(PY) scripts/download.py --source zenodo
	$(PY) scripts/download.py --source ans --only ans_pda057

verify-hashes:        ## confere o SHA-256 dos arquivos da ANS já baixados, sem baixar
	$(PY) scripts/download.py --source ans --verify-only

verify-release:       ## confere o SHA-256 dos parquets do snapshot, sem baixar
	$(PY) scripts/download.py --source release --verify-only

convert:              ## extrai os zips e converte para parquet, com prova de contagem por arquivo
	$(PY) scripts/extract.py
	$(PY) scripts/convert.py

profile:              ## perfil descritivo dos parquets (opcional; não publicado)
	$(PY) scripts/profile.py

analyze:              ## roda as análises A a H e grava results/tables
	@set -e; for s in $(ANALYSES); do echo "== $$s"; $(PY) analysis/$$s.py; done

figures:              ## gera as figuras a partir de results/tables
	$(PY) analysis/30_figuras.py

check-numbers:        ## confere os números principais (tabelas, recálculo à parte e texto) contra expected/numbers.json
	$(PY) scripts/check_numbers.py --recalculate

recalculate:          ## só o recálculo à parte, em review/recalculated_numbers.csv
	$(PY) review/recalculate.py

paper:                ## gera o PDF do relatório técnico (precisa do Quarto 1.11)
	quarto typst compile --root . --font-path paper/fonts paper/relatorio-tecnico.typ paper/glosa-aberta_relatorio-tecnico_v1.0.pdf

test:                 ## testes rápidos com dados sintéticos
	$(PY) -m pytest -q

lint:
	$(PY) -m ruff check .

all: download verify-hashes convert analyze figures check-numbers   ## caminho completo a partir da ANS

reproduce: download-release verify-release analyze figures check-numbers   ## caminho exato a partir do snapshot

clean-tmp:
	rm -rf "$(GLOSA_DATA_DIR)/_tmp"
