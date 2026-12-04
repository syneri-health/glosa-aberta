"""Fixture SINTÉTICO: seis eventos inventados, com o mesmo esquema dos parquets do TISS hospitalar.

Nenhuma linha vem da ANS. Os valores foram escolhidos para que os resultados sejam conferíveis à mão:

  E1  informado 1.000      pago 1.000   glosa 0          pago sem glosa
  E2  informado 2.000      pago 1.500   glosa 500        pago com glosa
  E3  informado 3.000      pago 0       glosa 0          pago zero e glosa zero
  E4  informado 100.000.000 pago 100    glosa 99.999.900 item com informado 1.000 vezes o pago (R2)
  E5  informado 4.000      pago 3.960   glosa 40         pago com glosa (1%)
  E6  informado 2.000.000  pago 0       glosa 2.000.000  evento de R$ 1 mi ou mais (fora de S1)

Principal (sem E4): informado 2.010.000, glosa 2.000.540. S1 (sem E4 e E6): informado 10.000, glosa 540.
"""
import os
import subprocess
import sys
from pathlib import Path

import duckdb
import pytest

REPO = Path(__file__).resolve().parent.parent

CONS_COLS = """ID_EVENTO_ATENCAO_SAUDE BIGINT, ID_PLANO BIGINT, FAIXA_ETARIA VARCHAR, SEXO VARCHAR,
CD_MUNICIPIO_BENEFICIARIO VARCHAR, PORTE VARCHAR, CD_MODALIDADE INTEGER, NM_MODALIDADE VARCHAR,
CD_MUNICIPIO_PRESTADOR VARCHAR, UF_PRESTADOR VARCHAR, TEMPO_DE_PERMANENCIA INTEGER, ANO_MES_EVENTO VARCHAR,
CD_CARATER_ATENDIMENTO VARCHAR, CD_TIPO_INTERNACAO VARCHAR, CD_REGIME_INTERNACAO VARCHAR, CD_MOTIVO_SAIDA VARCHAR,
CID_1 VARCHAR, CID_2 VARCHAR, CID_3 VARCHAR, CID_4 VARCHAR, QT_DIARIA_ACOMPANHANTE DECIMAL(18,2), QT_DIARIA_UTI DECIMAL(18,2),
IND_ACIDENTE_DOENCA VARCHAR, VL_EVENTO_INFORMADO DECIMAL(18,2), VL_EVENTO_PAGO DECIMAL(18,2), VL_EVENTO_GLOSA DECIMAL(18,2),
LG_VALOR_PREESTABELECIDO INTEGER"""
DET_COLS = """ID_EVENTO_ATENCAO_SAUDE BIGINT, UF_PRESTADOR VARCHAR, TEMPO_DE_PERMANENCIA INTEGER, ANO_MES_EVENTO VARCHAR,
CD_PROCEDIMENTO VARCHAR, CD_TABELA_REFERENCIA VARCHAR, QT_ITEM_EVENTO_INFORMADO DECIMAL(18,4), VL_ITEM_EVENTO_INFORMADO DECIMAL(18,2),
QT_ITEM_EVENTO_PAGO DECIMAL(18,4), VL_ITEM_EVENTO_PAGO DECIMAL(18,2), VL_ITEM_PAGO_FORNECEDOR DECIMAL(18,2), UNIDADE_MEDIDA VARCHAR,
IND_PACOTE INTEGER, IND_TABELA_PROPRIA INTEGER"""
REM_COLS = "ID_EVENTO_ATENCAO_SAUDE BIGINT, CD_MODELO_REMUNERACAO VARCHAR, VL_TOTAL_REMUNERACAO DECIMAL(18,2)"

# (id, mês, informado, pago, glosa)
EVENTS = [
    (1000000001, "2025-01", 1000, 1000, 0),
    (1000000002, "2025-02", 2000, 1500, 500),
    (1000000003, "2025-03", 3000, 0, 0),
    (1000000004, "2025-09", 100000000, 100, 99999900),
    (1000000005, "2025-08", 4000, 3960, 40),
    (1000000006, "2025-10", 2000000, 0, 2000000),
]


def build(data_dir: Path):
    pq = data_dir / "parquet"
    pq.mkdir(parents=True, exist_ok=True)
    c = duckdb.connect()
    c.sql(f"create table cons ({CONS_COLS})")
    c.sql(f"create table det ({DET_COLS})")
    c.sql(f"create table rem ({REM_COLS})")
    for i, (eid, am, inf, pago, glosa) in enumerate(EVENTS):
        c.execute("insert into cons values (?, 123456, '30 a 39 anos', 'Feminino', NULL, 'GRANDE', 1, 'Medicina De Grupo',"
                  " NULL, 'SP', 3, ?, '1', '1', '1', '11', 'O80', NULL, NULL, NULL, 0, 0, '9', ?, ?, ?, 0)",
                  [eid, am, inf, pago, glosa])
        if eid == 1000000004:
            # item em escala: informado 1.000 vezes o pago (assinatura R1)
            items = [("63", "031", 100000, 100), ("22", "10102019", 99900000, 0)]
        else:
            items = [("63", "031", inf * 0.6, pago * 0.6), ("22", "31309054", inf * 0.4, pago * 0.4)]
        for tab, code, vi, vp in items:
            c.execute("insert into det values (?, 'SP', 3, ?, ?, ?, 1, ?, 1, ?, 0, 'UN', 0, 0)", [eid, am, code, tab, vi, vp])
        c.execute("insert into rem values (?, '01', ?)", [eid, inf])
    for t in ("cons", "det", "rem"):
        c.sql(f"copy {t} to '{pq / (t + '.parquet')}' (format parquet)")
    c.close()


@pytest.fixture(scope="session")
def synthetic(tmp_path_factory):
    data = tmp_path_factory.mktemp("data")
    build(data)
    tables = data / "tables"
    tables.mkdir()
    env = dict(os.environ, GLOSA_DATA_DIR=str(data), GLOSA_TABLES_DIR=str(tables),
               GLOSA_DUCKDB_MEMORY="1GB", GLOSA_DUCKDB_THREADS="2")
    return data, tables, env


def run(script, env):
    r = subprocess.run([sys.executable, str(REPO / script)], env=env, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    return r
