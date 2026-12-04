#!/usr/bin/env python3
"""Converte os 972 CSVs TISS HOSPITALAR 2025 em parquet (1 arquivo por tipo) e PROVA que nenhuma linha se perdeu.

Saidas em $GLOSA_DATA_DIR/parquet: cons.parquet, det.parquet, rem.parquet, CONTAGEM_ARQUIVOS.csv,
        MEDICOES_PRE_CONVERSAO.txt
Leitura ESTRITA (sem ignore_errors). Qualquer anomalia aborta com erro.
Todas as linhas de dados vao para o parquet; colunas extras: ARQ_UF, ARQ_ANOMES, ARQ_NOME.
"""
import duckdb, os, sys, glob, shutil, time
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'analysis'))
from _paths import EXTRACTED, PARQUET, TMP as _TMP  # noqa: E402

SRC = f'{EXTRACTED}/TISS/HOSPITALAR/2025'
BASE = str(PARQUET)
TMP = str(_TMP / 'convert')
os.makedirs(BASE, exist_ok=True)
os.makedirs(TMP, exist_ok=True)

V, D, I, B = 'VARCHAR', 'DECIMAL(18,2)', 'INTEGER', 'BIGINT'
Q4 = 'DECIMAL(18,4)'  # QT_ITEM_* do DET tem ate 4 casas (medido: ex. 253,423); DECIMAL(18,2) arredondaria o dado
SCHEMA = {
 'CONS': [('ID_EVENTO_ATENCAO_SAUDE', B), ('ID_PLANO', None), ('FAIXA_ETARIA', V), ('SEXO', V),
  ('CD_MUNICIPIO_BENEFICIARIO', V), ('PORTE', V), ('CD_MODALIDADE', I), ('NM_MODALIDADE', V),
  ('CD_MUNICIPIO_PRESTADOR', V), ('UF_PRESTADOR', V), ('TEMPO_DE_PERMANENCIA', I), ('ANO_MES_EVENTO', V),
  ('CD_CARATER_ATENDIMENTO', V), ('CD_TIPO_INTERNACAO', V), ('CD_REGIME_INTERNACAO', V), ('CD_MOTIVO_SAIDA', V),
  ('CID_1', V), ('CID_2', V), ('CID_3', V), ('CID_4', V), ('QT_DIARIA_ACOMPANHANTE', D), ('QT_DIARIA_UTI', D),
  ('IND_ACIDENTE_DOENCA', V), ('VL_EVENTO_INFORMADO', D), ('VL_EVENTO_PAGO', D), ('VL_EVENTO_GLOSA', D),
  ('LG_VALOR_PREESTABELECIDO', I)],
 'DET': [('ID_EVENTO_ATENCAO_SAUDE', B), ('UF_PRESTADOR', V), ('TEMPO_DE_PERMANENCIA', I), ('ANO_MES_EVENTO', V),
  ('CD_PROCEDIMENTO', V), ('CD_TABELA_REFERENCIA', V), ('QT_ITEM_EVENTO_INFORMADO', Q4), ('VL_ITEM_EVENTO_INFORMADO', D),
  ('QT_ITEM_EVENTO_PAGO', Q4), ('VL_ITEM_EVENTO_PAGO', D), ('VL_ITEM_PAGO_FORNECEDOR', D), ('UNIDADE_MEDIDA', V),
  ('IND_PACOTE', I), ('IND_TABELA_PROPRIA', I)],
 'REM': [('ID_EVENTO_ATENCAO_SAUDE', B), ('CD_MODELO_REMUNERACAO', V), ('VL_TOTAL_REMUNERACAO', D)],
}
OUT = {'CONS': 'cons', 'DET': 'det', 'REM': 'rem'}

def log(m):
    print(time.strftime('%F %T'), m, flush=True)

MEM = os.environ.get('GLOSA_DUCKDB_MEMORY', '10GB')
THR = os.environ.get('GLOSA_DUCKDB_THREADS', '8')


def con():
    c = duckdb.connect()
    c.execute(f"SET memory_limit='{MEM}'; SET threads={THR}; SET temp_directory='{TMP}'; SET preserve_insertion_order=false")
    return c

def glob_(t):
    return f'{SRC}/*/*_HOSP_{t}.csv'

def read_csv_sql(t, cols, allvarchar=False):
    cs = ', '.join(f"'{n}': '{ty if not allvarchar else V}'" for n, ty in cols)
    return (f"read_csv('{glob_(t)}', delim=';', quote='\"', escape='\"', header=true, decimal_separator=',', "
            f"columns={{{cs}}}, filename=true, strict_mode=true, null_padding=false, ignore_errors=false)")

meas = []
def M(s):
    log(s); meas.append(s)

# ---------- 0. cabecalhos conferidos contra o esquema ----------
files = {t: sorted(glob.glob(glob_(t))) for t in SCHEMA}
for t, fl in files.items():
    assert len(fl) == 324, (t, len(fl))
    esperado = ';'.join(n for n, _ in SCHEMA[t])
    for f in fl:
        with open(f, 'rb') as fh:
            h = fh.readline().decode('utf-8').rstrip('\r\n')
        assert h == esperado, f'cabecalho diferente em {f}: {h}'
M('0. cabecalhos: 972 arquivos conferidos contra o esquema, todos identicos.')

# ---------- 1. medicao do ID e do ID_PLANO (todas as linhas, como VARCHAR) ----------
c = con()
for t in ['CONS']:
    cols = [(n, V) for n, _ in SCHEMA[t]]
    r = c.execute(f"""select count(*), min(length(ID_EVENTO_ATENCAO_SAUDE)), max(length(ID_EVENTO_ATENCAO_SAUDE)),
        sum((not regexp_matches(ID_EVENTO_ATENCAO_SAUDE,'^[0-9]+$'))::int),
        min(length(ID_PLANO)), max(length(ID_PLANO)), sum((not regexp_matches(ID_PLANO,'^[0-9]+$'))::int),
        sum((ID_PLANO is null or ID_PLANO='')::int)
        from {read_csv_sql(t, cols, True)}""").fetchone()
    M(f'1. CONS ID_EVENTO: linhas={r[0]} len_min={r[1]} len_max={r[2]} nao_numericos={r[3]}')
    M(f'1. CONS ID_PLANO: len_min={r[4]} len_max={r[5]} nao_numericos={r[6]} vazios={r[7]}')
    cons_id = r
for t in ['DET', 'REM']:
    cols = [(n, V) for n, _ in SCHEMA[t]]
    r = c.execute(f"""select count(*), min(length(ID_EVENTO_ATENCAO_SAUDE)), max(length(ID_EVENTO_ATENCAO_SAUDE)),
        sum((not regexp_matches(ID_EVENTO_ATENCAO_SAUDE,'^[0-9]+$'))::int)
        from {read_csv_sql(t, cols, True)}""").fetchone()
    M(f'1. {t} ID_EVENTO: linhas={r[0]} len_min={r[1]} len_max={r[2]} nao_numericos={r[3]}')
    assert r[3] == 0 and r[2] <= 15, f'ID {t} nao cabe em BIGINT com folga'
assert cons_id[3] == 0 and cons_id[2] <= 15
# ID_PLANO: BIGINT se numerico e curto, senao VARCHAR
plano_tipo = B if (cons_id[6] == 0 and cons_id[5] <= 15) else V
M(f'1. decisao: ID_EVENTO_ATENCAO_SAUDE=BIGINT (10 digitos, todos numericos); ID_PLANO={plano_tipo}')
SCHEMA['CONS'] = [(n, plano_tipo if n == 'ID_PLANO' else ty) for n, ty in SCHEMA['CONS']]

# ---------- 2. validacao de formato das colunas numericas (evita arredondamento/coercao silenciosos) ----------
for t in SCHEMA:
    cols = [(n, V) for n, _ in SCHEMA[t]]
    for n, ty in SCHEMA[t]:
        if ty == D:
            rx = r'^-?[0-9]+(,[0-9]{1,2})?$'
        elif ty == Q4:
            rx = r'^-?[0-9]+(,[0-9]{1,4})?$'
        elif ty in (I, B):
            rx = r'^-?[0-9]+$'
        else:
            continue
        bad = c.execute(f"""select count(*), any_value("{n}") from {read_csv_sql(t, cols, True)}
            where "{n}" is not null and "{n}" <> '' and not regexp_matches("{n}", '{rx}')""").fetchone()
        assert bad[0] == 0, f'{t}.{n}: {bad[0]} valores fora do formato {rx}, ex.: {bad[1]!r} -> PARE e reporte'
M('2. formato: DET.QT_ITEM_EVENTO_INFORMADO/PAGO tem ate 4 casas decimais (ex. 253,423) -> DECIMAL(18,4), nao (18,2), para nao arredondar. Todas as colunas DECIMAL (<=2 casas, virgula) e INTEGER/BIGINT validadas por regex em todas as linhas: 0 violacoes.')

# ---------- 3. conversao ----------
if os.path.exists(f'{BASE}/_stage'):
    shutil.rmtree(f'{BASE}/_stage')
for t in SCHEMA:
    t0 = time.time()
    out = f'{BASE}/{OUT[t]}.parquet'
    if os.path.exists(out):
        os.remove(out)
    sel = ', '.join(f'"{n}"' for n, _ in SCHEMA[t])
    sql = f"""COPY (select {sel},
        regexp_extract(filename, '/([A-Z]{{2}})_([0-9]{{6}})_HOSP_{t}\\.csv$', 1) as ARQ_UF,
        regexp_extract(filename, '/([A-Z]{{2}})_([0-9]{{6}})_HOSP_{t}\\.csv$', 2) as ARQ_ANOMES,
        regexp_extract(filename, '/([A-Z]{{2}}_[0-9]{{6}}_HOSP_{t}\\.csv)$', 1) as ARQ_NOME
        from {read_csv_sql(t, SCHEMA[t])}) TO '{out}' (FORMAT parquet, COMPRESSION zstd, ROW_GROUP_SIZE 1000000)"""
    c.execute(sql)
    log(f'3. {t}: parquet escrito em {time.time()-t0:.0f}s, {os.path.getsize(out)/1e6:.0f} MB')

# ---------- 4. prova de contagem por arquivo ----------
def fisico(f):
    """linhas fisicas de dados = LF - 1 (cabecalho); confere CRLF e ultimo byte."""
    lf = crlf = 0; last = b''
    with open(f, 'rb') as fh:
        prev = b''
        while True:
            b = fh.read(8 << 20)
            if not b: break
            lf += b.count(b'\n'); crlf += b.count(b'\r\n')
            if prev.endswith(b'\r') and b.startswith(b'\n'): crlf += 1
            prev = b[-1:]; last = b[-1:]
    linhas = lf + (0 if last == b'\n' else 1) - 1
    return f, linhas, lf, crlf, last == b'\n'

rows = []
falhas = []
for t in SCHEMA:
    with ThreadPoolExecutor(6) as ex:
        fis = {os.path.basename(f): (l, lf, crlf, ult) for f, l, lf, crlf, ult in ex.map(fisico, files[t])}
    pq = dict(c.execute(f"select ARQ_NOME, count(*) from '{BASE}/{OUT[t]}.parquet' group by 1").fetchall())
    assert set(pq) <= set(fis), 'arquivo no parquet que nao existe como CSV'
    for nome in sorted(fis):
        l, lf, crlf, ult = fis[nome]
        p = pq.get(nome, 0)
        ok = (l == p) and (lf == crlf) and ult
        rows.append((nome, l, p, 'OK' if ok else 'FALHA'))
        if not ok:
            falhas.append((nome, l, p, lf, crlf, ult))
with open(f'{BASE}/CONTAGEM_ARQUIVOS.csv', 'w') as fh:
    fh.write('arquivo,linhas_csv,linhas_parquet,ok\n')
    for r in rows:
        fh.write(','.join(map(str, r)) + '\n')
M(f'4. contagem: {sum(r[3]=="OK" for r in rows)}/{len(rows)} arquivos OK '
  f'(criterio: linhas fisicas-1 == linhas parquet; LF==CRLF em todas as linhas; arquivo termina em LF).')
for t in SCHEMA:
    a = sum(r[1] for r in rows if r[0].endswith(f'_{t}.csv')); b = sum(r[2] for r in rows if r[0].endswith(f'_{t}.csv'))
    M(f'4. total {t}: csv={a} parquet={b}')
with open(f'{BASE}/MEDICOES_PRE_CONVERSAO.txt', 'w') as fh:
    fh.write('\n'.join(meas) + '\n')
shutil.rmtree(TMP, ignore_errors=True)
if falhas:
    print('FALHAS:', falhas[:20]); sys.exit(1)
log('FIM OK')
