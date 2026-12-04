"""Caminhos e parâmetros comuns a todos os scripts.

Os dados ficam fora do repositório, em GLOSA_DATA_DIR (padrão: ./data). Estrutura:

    $GLOSA_DATA_DIR/
        ans/                 arquivos baixados da ANS (espelha o caminho depois de /FTP/PDA/)
        extracted/           CSVs extraídos dos zips
        parquet/             cons.parquet, det.parquet, rem.parquet (ou GLOSA_PARQUET_DIR)
        derived/             flags_evento.parquet (gerado por analysis/01)
        external/            CNES 202609 e TUSS 202609 (opcionais, ver docs/metodo.md)
        internal/            saídas que não são publicadas
        _tmp/                temporários do DuckDB

As tabelas vão para results/tables (ou GLOSA_TABLES_DIR) e as figuras para results/figures
(ou GLOSA_FIGURES_DIR).
"""
import os
import shutil
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DATA = Path(os.environ.get("GLOSA_DATA_DIR", REPO / "data")).resolve()
ANS = DATA / "ans"
EXTRACTED = DATA / "extracted"
PARQUET = Path(os.environ.get("GLOSA_PARQUET_DIR", DATA / "parquet")).resolve()
DERIVED = DATA / "derived"
EXTERNAL = DATA / "external"
INTERNAL = DATA / "internal"
TMP = DATA / "_tmp"
TABLES = Path(os.environ.get("GLOSA_TABLES_DIR", REPO / "results" / "tables")).resolve()
FIGURES = Path(os.environ.get("GLOSA_FIGURES_DIR", REPO / "results" / "figures")).resolve()
DICT = REPO / "dictionary"

CONS = PARQUET / "cons.parquet"
DET = PARQUET / "det.parquet"
REM = PARQUET / "rem.parquet"
FLAGS = DERIVED / "flags_evento.parquet"

for _d in (DERIVED, INTERNAL, TMP, TABLES):
    _d.mkdir(parents=True, exist_ok=True)


def duck_settings(memory, threads, tmp_name):
    """SQL de configuração do DuckDB. GLOSA_DUCKDB_MEMORY e GLOSA_DUCKDB_THREADS sobrepõem os padrões."""
    memory = os.environ.get("GLOSA_DUCKDB_MEMORY", memory)
    threads = os.environ.get("GLOSA_DUCKDB_THREADS", threads)
    tmp = TMP / tmp_name
    tmp.mkdir(parents=True, exist_ok=True)
    return f"set memory_limit='{memory}'; set threads={threads}; set temp_directory='{tmp}'"


def register_views(con, flags=True):
    """Cria as views cons_pq, det_pq, rem_pq e flags_pq sobre os parquets."""
    for name, path in (("cons_pq", CONS), ("det_pq", DET), ("rem_pq", REM)):
        if not path.exists():
            raise SystemExit(f"arquivo não encontrado: {path} (rode make convert ou baixe o snapshot)")
        con.sql(f"create or replace view {name} as select * from read_parquet('{path}')")
    if flags:
        if not FLAGS.exists():
            raise SystemExit(f"arquivo não encontrado: {FLAGS} (rode analysis/01_qualidade_escala.py)")
        con.sql(f"create or replace view flags_pq as select * from read_parquet('{FLAGS}')")


def cleanup_tmp(tmp_name):
    shutil.rmtree(TMP / tmp_name, ignore_errors=True)
