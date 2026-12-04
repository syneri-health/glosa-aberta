#!/usr/bin/env python3
"""Perfil DESCRITIVO de {cons,det,rem}.parquet -> $GLOSA_DATA_DIR/profile/PERFIL.md + perfil_*.csv (não publicado).
Nao remove nada, nao interpreta, nao analisa glosa. Opcional: não entra em nenhum número do relatório."""
import duckdb, os, sys, csv, time, shutil, decimal
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'analysis'))
from _paths import PARQUET, DATA, TMP as _TMP  # noqa: E402

BASE = str(DATA / 'profile')
os.makedirs(BASE, exist_ok=True)
TMP = str(_TMP / 'profile')
os.makedirs(TMP, exist_ok=True)
c = duckdb.connect()
c.execute(f"SET memory_limit='10GB'; SET threads=8; SET temp_directory='{TMP}'; SET preserve_insertion_order=false")
for t in ('cons', 'det', 'rem'):
    c.execute(f"create view {t} as select * from '{PARQUET}/{t}.parquet'")
TIPOS = {'CONS': 'cons', 'DET': 'det', 'REM': 'rem'}
md = []

def log(m): print(time.strftime('%F %T'), m, flush=True)
def q(sql):
    cur = c.execute(sql); return [d[0] for d in cur.description], cur.fetchall()
def fmt(v):
    if v is None: return ''
    if isinstance(v, decimal.Decimal): return format(v, 'f')
    if isinstance(v, float): return repr(v)
    return str(v)
def save(name, cols, rows):
    with open(f'{BASE}/perfil_{name}.csv', 'w', newline='') as fh:
        w = csv.writer(fh); w.writerow(cols)
        for r in rows: w.writerow([fmt(x) for x in r])
def table(cols, rows, limit=None):
    rows = rows if limit is None else rows[:limit]
    s = '| ' + ' | '.join(cols) + ' |\n|' + '|'.join(['---'] * len(cols)) + '|\n'
    for r in rows: s += '| ' + ' | '.join(fmt(x) for x in r) + ' |\n'
    return s
def H(t): md.append(t + '\n')
def emit(name, cols, rows, limit=60, titulo=None):
    save(name, cols, rows)
    if titulo: H(f'**{titulo}** (`perfil_{name}.csv`' + (f', {len(rows)} linhas, mostrando {limit}' if limit and len(rows) > limit else '') + ')')
    md.append(table(cols, rows, limit))

H('# PERFIL descritivo - TISS HOSPITALAR 2025 (ANS)\n')
H(f'Gerado por `scripts/profile.py` em {time.strftime("%F %T")} sobre `cons.parquet`, `det.parquet`, `rem.parquet`. '
  'Somente contagens e estatisticas descritivas; nada foi removido ou interpretado. "vazio" = NULL (o DuckDB le `""` entre aspas como NULL; nao ha string vazia no parquet - conferido). '
  'Medicoes pre-conversao (tamanho/formato do ID, casas decimais) em `MEDICOES_PRE_CONVERSAO.txt`.')

# 1. linhas por UF e mes
log('1 linhas UF x mes')
H('## 1. Linhas por UF e mes (arquivo de origem)')
longrows = []
for T, t in TIPOS.items():
    cols, rows = q(f"select '{T}' tipo, ARQ_UF uf, ARQ_ANOMES anomes, count(*) linhas from {t} group by all order by 2,3")
    longrows += rows
    tot = sum(r[3] for r in rows)
    H(f'### {T}: total {tot} linhas em {len(rows)} arquivos')
    meses = sorted({r[2] for r in rows}); ufs = sorted({r[1] for r in rows})
    d = {(r[1], r[2]): r[3] for r in rows}
    pc = ['UF'] + [m[4:] for m in meses] + ['total']
    pr = [[u] + [d.get((u, m), 0) for m in meses] + [sum(d.get((u, m), 0) for m in meses)] for u in ufs]
    pr.append(['TOTAL'] + [sum(d.get((u, m), 0) for u in ufs) for m in meses] + [tot])
    md.append(table(pc, pr))
save('linhas_uf_mes', ['tipo', 'uf', 'anomes', 'linhas'], longrows)
H('(colunas = mes de 2025; tabela longa completa em `base/perfil_linhas_uf_mes.csv`)')

# 2. colunas
log('2 colunas')
H('## 2. Nulos, vazios, zeros, negativos, min/max/soma por coluna')
colrows = []
for T, t in TIPOS.items():
    cols, defs = q(f"select column_name, column_type from (describe select * from {t}) where not starts_with(column_name,'ARQ_')")
    for name, ty in defs:
        num = ty.startswith(('DECIMAL', 'INTEGER', 'BIGINT'))
        qn = f'"{name}"'
        if num:
            sql = (f"select count(*), count(*) filter(where {qn} is null), 0, count(*) filter(where {qn}=0), count(*) filter(where {qn}<0), "
                   f"min({qn})::varchar, max({qn})::varchar, sum({qn})::varchar, approx_count_distinct({qn}) from {t}")
        else:
            sql = (f"select count(*), count(*) filter(where {qn} is null), count(*) filter(where {qn}=''), null, null, "
                   f"min({qn})::varchar, max({qn})::varchar, null, approx_count_distinct({qn}) from {t}")
        r = c.execute(sql).fetchone()
        colrows.append((T, name, ty) + r)
cc = ['tabela', 'coluna', 'tipo', 'linhas', 'nulos', 'vazios_str', 'zeros', 'negativos', 'min', 'max', 'soma', 'distintos_aprox']
for T in TIPOS:
    sub = [r for r in colrows if r[0] == T]
    save_rows = sub
    H(f'### {T}')
    md.append(table(cc[1:], [r[1:] for r in sub]))
save('colunas', cc, colrows)
H('(`min`/`max` de colunas texto sao ordem lexicografica; `zeros`/`negativos`/`soma` so existem para colunas numericas; `distintos_aprox` e HyperLogLog.)')


# 2b. linhas do DET com valores nulos (descritivo)
r = c.execute("""select count(*), count(distinct ID_EVENTO_ATENCAO_SAUDE),
   count(*) filter(where VL_ITEM_EVENTO_INFORMADO is null and VL_ITEM_EVENTO_PAGO is null and QT_ITEM_EVENTO_INFORMADO is null and QT_ITEM_EVENTO_PAGO is null and VL_ITEM_PAGO_FORNECEDOR is null and TEMPO_DE_PERMANENCIA is null),
   count(*) filter(where (VL_ITEM_EVENTO_INFORMADO is null) <> (TEMPO_DE_PERMANENCIA is null)),
   count(*) filter(where UNIDADE_MEDIDA is null and VL_ITEM_EVENTO_INFORMADO is not null)
   from det where VL_ITEM_EVENTO_INFORMADO is null""").fetchone()
H(f'**DET, linhas com VL_ITEM_EVENTO_INFORMADO nulo**: {r[0]} linhas em {r[1]} IDs; destas, {r[2]} tem simultaneamente nulos VL_ITEM_EVENTO_INFORMADO/PAGO, QT_ITEM_EVENTO_INFORMADO/PAGO, VL_ITEM_PAGO_FORNECEDOR e TEMPO_DE_PERMANENCIA; {r[3]} divergem entre VL informado nulo e TEMPO nulo.')
r = c.execute("""select count(*) filter(where TEMPO_DE_PERMANENCIA<0), count(*) filter(where TEMPO_DE_PERMANENCIA=-1), count(*) filter(where TEMPO_DE_PERMANENCIA<-1) from cons""").fetchone()
H(f'**CONS.TEMPO_DE_PERMANENCIA negativo**: {r[0]} linhas (= -1: {r[1]}; < -1: {r[2]}).')

# 3. coerencia arquivo x conteudo
log('3 coerencia')
H('## 3. Coerencia nome do arquivo x conteudo')
rows = []
for T, t in (('CONS', 'cons'), ('DET', 'det')):
    r = c.execute(f"""select count(*), count(*) filter(where UF_PRESTADOR is null), count(*) filter(where ARQ_UF <> UF_PRESTADOR),
        count(*) filter(where ANO_MES_EVENTO is null), count(*) filter(where ARQ_ANOMES <> replace(ANO_MES_EVENTO,'-','')),
        count(*) filter(where ARQ_UF <> UF_PRESTADOR or ARQ_ANOMES <> replace(ANO_MES_EVENTO,'-','')) from {t}""").fetchone()
    rows.append((T,) + r)
    det = c.execute(f"""select ARQ_UF, UF_PRESTADOR, count(*) from {t} where ARQ_UF <> UF_PRESTADOR group by all order by 3 desc limit 15""").fetchall()
    det2 = c.execute(f"""select ARQ_ANOMES, ANO_MES_EVENTO, count(*) from {t} where ARQ_ANOMES <> replace(ANO_MES_EVENTO,'-','') group by all order by 3 desc limit 15""").fetchall()
    save(f'coerencia_{t.lower()}_uf_top', ['ARQ_UF', 'UF_PRESTADOR', 'linhas'], det)
    save(f'coerencia_{t.lower()}_mes_top', ['ARQ_ANOMES', 'ANO_MES_EVENTO', 'linhas'], det2)
emit('coerencia', ['tabela', 'linhas', 'UF_PRESTADOR_nulo', 'ARQ_UF<>UF_PRESTADOR', 'ANO_MES_EVENTO_nulo', 'ARQ_ANOMES<>ANO_MES_EVENTO', 'qualquer_divergencia'], rows, None)
H('REM nao tem UF_PRESTADOR nem ANO_MES_EVENTO (so ID, modelo e valor): nao ha o que comparar. Pares divergentes mais frequentes (top 15) em `perfil_coerencia_{cons,det}_{uf,mes}_top.csv`.')

# 4. duplicatas
log('4 duplicatas')
H('## 4. Duplicatas')
dup = []
# 4a CONS por ID
r = c.execute("""with g as (select ID_EVENTO_ATENCAO_SAUDE id, count(*) n, count(distinct ARQ_NOME) narq, count(distinct ARQ_UF) nuf, count(distinct ARQ_ANOMES) nmes from cons group by 1)
 select count(*), sum(n), count(*) filter(where n>1), sum(n-1) filter(where n>1),
        count(*) filter(where narq>1), sum(n) filter(where narq>1),
        count(*) filter(where narq>1 and nuf=1 and nmes>1), count(*) filter(where narq>1 and nuf>1 and nmes=1), count(*) filter(where narq>1 and nuf>1 and nmes>1),
        max(n), max(narq) from g""").fetchone()
for k, v in zip(['CONS: IDs distintos', 'CONS: linhas', 'CONS: IDs com >1 linha (total)', 'CONS: linhas excedentes (n-1) desses IDs',
                 'CONS: IDs presentes em >1 arquivo (ENTRE arquivos)', 'CONS: linhas desses IDs',
                 '  entre arquivos: mesma UF, meses diferentes (IDs)', '  entre arquivos: UFs diferentes, mesmo mes (IDs)', '  entre arquivos: UF e mes diferentes (IDs)',
                 'CONS: max linhas por ID', 'CONS: max arquivos por ID'], r):
    dup.append((k, v))
r = c.execute("""with g as (select ARQ_NOME, ID_EVENTO_ATENCAO_SAUDE id, count(*) n from cons group by 1,2 having count(*)>1)
 select count(*), coalesce(sum(n-1),0), count(distinct ARQ_NOME) from g""").fetchone()
dup += [('CONS: (arquivo,ID) repetidos DENTRO do mesmo arquivo - pares', r[0]), ('CONS: linhas excedentes dentro do mesmo arquivo', r[1]), ('CONS: arquivos afetados', r[2])]
# 4b linhas totalmente identicas
cons_cols = [x[0] for x in c.execute("describe select * from cons").fetchall() if not x[0].startswith('ARQ_')]
det_cols = [x[0] for x in c.execute("describe select * from det").fetchall() if not x[0].startswith('ARQ_')]
rem_cols = [x[0] for x in c.execute("describe select * from rem").fetchall() if not x[0].startswith('ARQ_')]
for T, t, cols in (('CONS', 'cons', cons_cols), ('DET', 'det', det_cols), ('REM', 'rem', rem_cols)):
    log(f'4 identicas {T}')
    allc = ', '.join(f'"{x}"' for x in cols)
    for rot, extra in (('colunas originais (ignora arquivo)', ''), ('colunas originais + arquivo (dentro do mesmo arquivo)', ', ARQ_NOME')):
        r = c.execute(f"""with g as (select count(*) n from {t} group by {allc}{extra})
            select count(*), count(*) filter(where n>1), coalesce(sum(n) filter(where n>1),0), coalesce(sum(n-1) filter(where n>1),0), max(n) from g""").fetchone()
        dup += [(f'{T} linhas totalmente identicas, {rot}: grupos distintos', r[0]), ('   grupos com >1 linha', r[1]), ('   linhas nesses grupos', r[2]),
                ('   linhas excedentes (copias alem da 1a)', r[3]), ('   max copias do mesmo grupo', r[4])]
# 4c DET e REM: ids em mais de um arquivo
for T, t in (('DET', 'det'), ('REM', 'rem')):
    r = c.execute(f"""with g as (select ID_EVENTO_ATENCAO_SAUDE id, count(distinct ARQ_NOME) narq from {t} group by 1)
        select count(*), count(*) filter(where narq>1), max(narq) from g""").fetchone()
    dup += [(f'{T}: IDs distintos', r[0]), (f'{T}: IDs presentes em >1 arquivo', r[1]), (f'{T}: max arquivos por ID', r[2])]
emit('duplicatas', ['medida', 'valor'], dup, None)
cols, rows = q("select n_linhas, count(*) eventos from (select ID_EVENTO_ATENCAO_SAUDE, count(*) n_linhas from rem group by 1) group by 1 order by 1")
H('**REM: distribuicao do numero de linhas por evento (ID)**')
emit('rem_linhas_por_evento', ['linhas_por_evento', 'eventos'], rows, 40)
cols, rows = q("select n_linhas, count(*) eventos from (select ID_EVENTO_ATENCAO_SAUDE, count(*) n_linhas from det group by 1) group by 1 order by 1")
save('det_linhas_por_evento', cols, rows)
cols, rows = q("select n_modelos, count(*) eventos from (select ID_EVENTO_ATENCAO_SAUDE, count(distinct CD_MODELO_REMUNERACAO) n_modelos from rem group by 1) group by 1 order by 1")
H('**REM: numero de modelos de remuneracao distintos por evento**')
emit('rem_modelos_por_evento', ['modelos_distintos', 'eventos'], rows, None)

# 5. integridade referencial
log('5 integridade')
H('## 5. Integridade referencial (por ID_EVENTO_ATENCAO_SAUDE)')
c.execute("create table cons_a as select ID_EVENTO_ATENCAO_SAUDE id, count(*) n, sum(VL_EVENTO_INFORMADO) vinf, sum(VL_EVENTO_PAGO) vpago, sum(VL_EVENTO_GLOSA) vglosa from cons group by 1")
c.execute("create table det_a as select ID_EVENTO_ATENCAO_SAUDE id, count(*) n, sum(VL_ITEM_EVENTO_INFORMADO) vinf, sum(VL_ITEM_EVENTO_PAGO) vpago from det group by 1")
c.execute("create table rem_a as select ID_EVENTO_ATENCAO_SAUDE id, count(*) n, sum(VL_TOTAL_REMUNERACAO) vrem from rem group by 1")
integ = []
def pair(nome, a, b, valcols_a, valtxt):
    # linhas de a cujo id nao existe em b
    sel = ', '.join(f'coalesce(sum({v}),0)' for v in valcols_a)
    r = c.execute(f"select count(*), coalesce(sum(n),0), {sel} from {a} where id not in (select id from {b})").fetchone()
    return (nome, r[0], r[1]) + tuple(r[2:]) 
r1 = pair('DET sem CONS', 'det_a', 'cons_a', ['vinf', 'vpago'], '')
r2 = pair('CONS sem DET', 'cons_a', 'det_a', ['vinf', 'vpago', 'vglosa'], '')
r3 = pair('REM sem CONS', 'rem_a', 'cons_a', ['vrem'], '')
r4 = pair('CONS sem REM', 'cons_a', 'rem_a', ['vinf', 'vpago', 'vglosa'], '')
rows = [
 ('DET sem CONS (por ID)', r1[1], r1[2], f'VL_ITEM_EVENTO_INFORMADO={fmt(r1[3])}; VL_ITEM_EVENTO_PAGO={fmt(r1[4])}'),
 ('CONS sem DET (por ID)', r2[1], r2[2], f'VL_EVENTO_INFORMADO={fmt(r2[3])}; VL_EVENTO_PAGO={fmt(r2[4])}; VL_EVENTO_GLOSA={fmt(r2[5])}'),
 ('REM sem CONS (por ID)', r3[1], r3[2], f'VL_TOTAL_REMUNERACAO={fmt(r3[3])}'),
 ('CONS sem REM (por ID)', r4[1], r4[2], f'VL_EVENTO_INFORMADO={fmt(r4[3])}; VL_EVENTO_PAGO={fmt(r4[4])}; VL_EVENTO_GLOSA={fmt(r4[5])}'),
]
# variante: chave (ID, UF do arquivo, mes do arquivo)
c.execute("create table cons_k as select distinct ID_EVENTO_ATENCAO_SAUDE id, ARQ_UF uf, ARQ_ANOMES am from cons")
c.execute("create table det_k as select ID_EVENTO_ATENCAO_SAUDE id, ARQ_UF uf, ARQ_ANOMES am, count(*) n, sum(VL_ITEM_EVENTO_INFORMADO) vinf, sum(VL_ITEM_EVENTO_PAGO) vpago from det group by 1,2,3")
c.execute("create table rem_k as select ID_EVENTO_ATENCAO_SAUDE id, ARQ_UF uf, ARQ_ANOMES am, count(*) n, sum(VL_TOTAL_REMUNERACAO) vrem from rem group by 1,2,3")
c.execute("create table cons_k2 as select ID_EVENTO_ATENCAO_SAUDE id, ARQ_UF uf, ARQ_ANOMES am, count(*) n, sum(VL_EVENTO_INFORMADO) vinf, sum(VL_EVENTO_PAGO) vpago, sum(VL_EVENTO_GLOSA) vglosa from cons group by 1,2,3")
c.execute("create table det_kk as select distinct id, uf, am from det_k")
c.execute("create table rem_kk as select distinct id, uf, am from rem_k")
def pairk(a, b, vals):
    sel = ', '.join(f'coalesce(sum({v}),0)' for v in vals)
    return c.execute(f"select count(*), coalesce(sum(n),0), {sel} from {a} x where not exists (select 1 from {b} y where y.id=x.id and y.uf=x.uf and y.am=x.am)").fetchone()
k1 = pairk('det_k', 'cons_k', ['vinf', 'vpago']); k2 = pairk('cons_k2', 'det_kk', ['vinf', 'vpago', 'vglosa'])
k3 = pairk('rem_k', 'cons_k', ['vrem']); k4 = pairk('cons_k2', 'rem_kk', ['vinf', 'vpago', 'vglosa'])
rows += [
 ('DET sem CONS (por ID+UF+mes do arquivo; chaves)', k1[0], k1[1], f'VL_ITEM_EVENTO_INFORMADO={fmt(k1[2])}; VL_ITEM_EVENTO_PAGO={fmt(k1[3])}'),
 ('CONS sem DET (por ID+UF+mes do arquivo; chaves)', k2[0], k2[1], f'VL_EVENTO_INFORMADO={fmt(k2[2])}; VL_EVENTO_PAGO={fmt(k2[3])}; VL_EVENTO_GLOSA={fmt(k2[4])}'),
 ('REM sem CONS (por ID+UF+mes do arquivo; chaves)', k3[0], k3[1], f'VL_TOTAL_REMUNERACAO={fmt(k3[2])}'),
 ('CONS sem REM (por ID+UF+mes do arquivo; chaves)', k4[0], k4[1], f'VL_EVENTO_INFORMADO={fmt(k4[2])}; VL_EVENTO_PAGO={fmt(k4[3])}; VL_EVENTO_GLOSA={fmt(k4[4])}'),
]
rows += [('(referencia) IDs distintos em CONS / DET / REM', *[x[0] for x in (c.execute("select count(*) from cons_a").fetchone(), c.execute("select count(*) from det_a").fetchone(), c.execute("select count(*) from rem_a").fetchone())], '')]
emit('integridade', ['relacao', 'ids_ou_chaves', 'linhas_envolvidas', 'valores_envolvidos'], rows, None)
H('Para "IDs" a contagem e de IDs distintos e "linhas" soma as linhas da tabela do lado esquerdo; os valores sao a soma dessas linhas. Na linha de referencia, as tres colunas numericas sao IDs distintos de CONS, DET e REM.')
# valores dos eventos CONS: soma de DET informado vs CONS informado (so descricao)
r = c.execute("select sum(vinf), sum(vpago) from det_a").fetchone(); r2 = c.execute("select sum(vinf), sum(vpago), sum(vglosa) from cons_a").fetchone()
H(f'Totais de referencia: DET VL_ITEM_EVENTO_INFORMADO={fmt(r[0])}, VL_ITEM_EVENTO_PAGO={fmt(r[1])}; CONS VL_EVENTO_INFORMADO={fmt(r2[0])}, VL_EVENTO_PAGO={fmt(r2[1])}, VL_EVENTO_GLOSA={fmt(r2[2])}; REM VL_TOTAL_REMUNERACAO={fmt(c.execute("select sum(vrem) from rem_a").fetchone()[0])}.')
for tb in ('cons_a','det_a','rem_a','cons_k','det_k','rem_k','cons_k2','det_kk','rem_kk'): c.execute(f'drop table {tb}')

# 6. ID e municipio
log('6 id/municipio')
H('## 6. Formato do ID e municipio do prestador')
rows = []
for T, t in TIPOS.items():
    r = c.execute(f"select min(length(ID_EVENTO_ATENCAO_SAUDE::varchar)), max(length(ID_EVENTO_ATENCAO_SAUDE::varchar)), min(ID_EVENTO_ATENCAO_SAUDE), max(ID_EVENTO_ATENCAO_SAUDE), count(*) filter(where ID_EVENTO_ATENCAO_SAUDE is null) from {t}").fetchone()
    rows.append((T,) + r)
emit('id_formato', ['tabela', 'len_min', 'len_max', 'id_min', 'id_max', 'id_nulos'], rows, None)
H('Formato medido ANTES da conversao (texto bruto, todas as linhas): ID com exatamente 10 digitos, 100% numerico, em CONS/DET/REM; ID_PLANO com 6-7 digitos, 100% numerico (ver `MEDICOES_PRE_CONVERSAO.txt`). Por isso BIGINT nao perde zeros a esquerda.')
cols, rows = q("select CD_MUNICIPIO_PRESTADOR is null as vazio, length(CD_MUNICIPIO_PRESTADOR) len, count(*) linhas from cons group by all order by 1,2")
emit('municipio_prestador_formato', cols, rows, None, 'CD_MUNICIPIO_PRESTADOR: nulo x comprimento (CONS)')
cols, rows = q("""select ARQ_UF uf, count(*) linhas, count(*) filter(where CD_MUNICIPIO_PRESTADOR is null) vazios,
   round(100.0*count(*) filter(where CD_MUNICIPIO_PRESTADOR is null)/count(*),3) pct_vazio,
   count(*) filter(where UF_PRESTADOR is distinct from ARQ_UF) uf_prest_diverge from cons group by 1 order by 1""")
tot = c.execute("select count(*), count(*) filter(where CD_MUNICIPIO_PRESTADOR is null) from cons").fetchone()
rows.append(('TOTAL', tot[0], tot[1], round(100.0 * tot[1] / tot[0], 3), None))
emit('municipio_prestador_vazio_uf', cols, rows, None, 'CD_MUNICIPIO_PRESTADOR vazio por UF do arquivo (CONS)')

# 7. distribuicoes
log('7 distribuicoes')
H('## 7. Distribuicoes de variaveis categoricas')
dist = []
def dist_add(T, t, var, exprs, vals=()):
    vs = ''.join(f', sum({v}) as s{i}' for i, v in enumerate(vals))
    cols, rows = q(f"select coalesce(({exprs})::varchar,'(nulo)') as valor, count(*) linhas, round(100.0*count(*)/(select count(*) from {t}),4) pct{vs} from {t} group by 1 order by 2 desc")
    for r in rows:
        dist.append((T, var, r[0], r[1], r[2]) + tuple(r[3:]) + (None,) * (2 - len(r[3:])))
    return rows
specs = [
 ('DET', 'det', 'CD_TABELA_REFERENCIA', 'CD_TABELA_REFERENCIA', ['VL_ITEM_EVENTO_INFORMADO', 'VL_ITEM_EVENTO_PAGO']),
 ('DET', 'det', 'IND_PACOTE', 'IND_PACOTE', ['VL_ITEM_EVENTO_INFORMADO', 'VL_ITEM_EVENTO_PAGO']),
 ('DET', 'det', 'IND_TABELA_PROPRIA', 'IND_TABELA_PROPRIA', ['VL_ITEM_EVENTO_INFORMADO', 'VL_ITEM_EVENTO_PAGO']),
 ('DET', 'det', 'UNIDADE_MEDIDA', 'UNIDADE_MEDIDA', ['VL_ITEM_EVENTO_INFORMADO', 'VL_ITEM_EVENTO_PAGO']),
 ('CONS', 'cons', 'LG_VALOR_PREESTABELECIDO', 'LG_VALOR_PREESTABELECIDO', ['VL_EVENTO_INFORMADO', 'VL_EVENTO_PAGO']),
 ('CONS', 'cons', 'PORTE', 'PORTE', ['VL_EVENTO_INFORMADO', 'VL_EVENTO_PAGO']),
 ('CONS', 'cons', 'CD_MODALIDADE x NM_MODALIDADE', "CD_MODALIDADE::varchar || ' - ' || coalesce(NM_MODALIDADE,'(nulo)')", ['VL_EVENTO_INFORMADO', 'VL_EVENTO_PAGO']),
 ('CONS', 'cons', 'SEXO', 'SEXO', []), ('CONS', 'cons', 'FAIXA_ETARIA', 'FAIXA_ETARIA', []),
 ('CONS', 'cons', 'IND_ACIDENTE_DOENCA', 'IND_ACIDENTE_DOENCA', []), ('CONS', 'cons', 'CD_CARATER_ATENDIMENTO', 'CD_CARATER_ATENDIMENTO', []),
 ('CONS', 'cons', 'CD_TIPO_INTERNACAO', 'CD_TIPO_INTERNACAO', []), ('CONS', 'cons', 'CD_REGIME_INTERNACAO', 'CD_REGIME_INTERNACAO', []),
 ('CONS', 'cons', 'CD_MOTIVO_SAIDA', 'CD_MOTIVO_SAIDA', []),
 ('REM', 'rem', 'CD_MODELO_REMUNERACAO', 'CD_MODELO_REMUNERACAO', ['VL_TOTAL_REMUNERACAO']),
]
for T, t, var, ex, vals in specs:
    rows = dist_add(T, t, var, ex.replace("'(nulo)'", "'(nulo)'"), vals)
    H(f'### {T}.{var}')
    names = ['valor', 'linhas', 'pct'] + [v for v in vals]
    md.append(table(names, [tuple(r) for r in rows], 40))
save('distribuicoes', ['tabela', 'variavel', 'valor', 'linhas', 'pct', 'soma_valor_1', 'soma_valor_2'], dist)
H('(`soma_valor_1/2`: para DET = VL_ITEM_EVENTO_INFORMADO / _PAGO; para CONS = VL_EVENTO_INFORMADO / _PAGO; para REM = VL_TOTAL_REMUNERACAO. Distribuicoes completas, sem corte de 40 linhas, em `base/perfil_distribuicoes.csv`. CID e CD_PROCEDIMENTO nao entram: cardinalidade alta.)')

with open(f'{BASE}/PERFIL.md', 'w') as fh:
    fh.write('\n'.join(md))
shutil.rmtree(TMP, ignore_errors=True)
log('FIM OK')
