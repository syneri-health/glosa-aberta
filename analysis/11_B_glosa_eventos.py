"""Análise B — Eventos com e sem glosa (TISS hospitalar 2025, ANS).

Rodar: python analysis/11_B_glosa_eventos.py   (duckdb; grava results/tables/B_*.csv)

POPULAÇÕES (lado a lado em toda tabela, colunas com prefixo p_ e s1_)
  principal (p_)  = todos os eventos exceto R2 (flags_evento.evento_escala). Nenhuma linha é deduplicada (ID é único no CONS).
  S1 (s1_)        = principal menos eventos com VL_EVENTO_INFORMADO >= 1.000.000 (Emenda 1).
GRUPOS (DEFINICOES.md)
  grupo_glosa: com_glosa (VL_EVENTO_GLOSA>0), sem_glosa (=0), glosa_negativa (<0; esperado vazio).
  grupo_pago : pago_positivo (VL_EVENTO_PAGO>0), pago_zero (=0), pago_negativo (<0; esperado vazio).
  'todos' em uma das dimensões = subtotal (ex.: grupo_glosa=com_glosa, grupo_pago=todos = todos os eventos com glosa).
RECORTES: total, PORTE, NM_MODALIDADE, UF_PRESTADOR (colunas recorte, valor_recorte).
COLUNAS DAS MEDIDAS (por prefixo p_/s1_)
  n_eventos; soma_informado/soma_pago/soma_glosa (R$); ticket_medio_informado, mediana_informado, ticket_medio_pago, mediana_pago
  (média e mediana de VL_EVENTO_INFORMADO e VL_EVENTO_PAGO por evento no grupo); glosa_media_por_evento (Σ glosa ÷ n do grupo).
ARQUIVOS
  B_grupos_glosa_pago.csv       tabela completa recorte × grupo_glosa × grupo_pago.
  B_taxas_glosa.csv             por recorte: n_eventos, n_com_glosa, taxa_glosa_numero = n_com_glosa/n_eventos,
                                soma_informado, soma_glosa, taxa_glosa_valor = Σ glosa/Σ informado, p_ e s1_.
  B_resumo_executivo.csv        pago sem glosa (sem_glosa & pago>0) e pago com glosa (com_glosa & pago>0): volume, ticket médio e mediana
                                (do pago e do informado), principal e S1; total de eventos com glosa e glosa média por evento glosado.
  B_pct_glosado_quantis.csv     distribuição de glosa/informado nos eventos com glosa e informado>0: n, quantis, média, p_ e s1_.
  B_pct_glosado_faixas.csv      faixas <1%, 1–10%, 10–50%, 50–99%, >=99% (limites: [a,b) exceto a última): eventos, proporção, Σ glosa,
                                Σ informado; eventos com glosa e informado<=0 (percentual indefinido) numa linha à parte.
AVISO: cobertura do TISS é incompleta e varia por operadora; não é estimativa nacional.
"""
import duckdb
from _paths import TABLES, duck_settings, register_views, cleanup_tmp
T = f'{TABLES}/'
c = duckdb.connect()
register_views(c)
c.sql(duck_settings('7GB', 6, '_tmp_a'))
c.sql("""create table b as select c.PORTE porte, c.NM_MODALIDADE modalidade, c.UF_PRESTADOR uf,
  c.VL_EVENTO_INFORMADO inf, c.VL_EVENTO_PAGO pago, c.VL_EVENTO_GLOSA glosa,
  (c.VL_EVENTO_INFORMADO>=1000000) inf1mi,
  case when c.VL_EVENTO_GLOSA>0 then 'com_glosa' when c.VL_EVENTO_GLOSA=0 then 'sem_glosa' else 'glosa_negativa' end gg,
  case when c.VL_EVENTO_PAGO>0 then 'pago_positivo' when c.VL_EVENTO_PAGO=0 then 'pago_zero' else 'pago_negativo' end gp
  from cons_pq c join flags_pq f using (ID_EVENTO_ATENCAO_SAUDE)
  where not coalesce(f.evento_escala,false)""")
POP = {'p': 'true', 's1': 'not inf1mi'}
def m(w, pre):
    return f"""count(*) filter(where {w}) {pre}_n_eventos, sum(inf) filter(where {w}) {pre}_soma_informado,
 sum(pago) filter(where {w}) {pre}_soma_pago, sum(glosa) filter(where {w}) {pre}_soma_glosa,
 avg(inf) filter(where {w}) {pre}_ticket_medio_informado, median(inf) filter(where {w}) {pre}_mediana_informado,
 avg(pago) filter(where {w}) {pre}_ticket_medio_pago, median(pago) filter(where {w}) {pre}_mediana_pago,
 sum(glosa) filter(where {w})/nullif(count(*) filter(where {w}),0) {pre}_glosa_media_por_evento"""
MEAS = ",\n ".join(m(w, p) for p, w in POP.items())
RECS = [("total","'total'","'todos'"),("PORTE","'PORTE'","porte"),("NM_MODALIDADE","'NM_MODALIDADE'","modalidade"),("UF_PRESTADOR","'UF_PRESTADOR'","uf")]
q = " union all ".join(f"""select {r} recorte, {v}::varchar valor_recorte, coalesce(gg,'todos') grupo_glosa, coalesce(gp,'todos') grupo_pago,
 {MEAS} from b group by grouping sets (({v},gg,gp),({v},gg),({v}))""" for _,r,v in RECS)
c.sql(f"copy ({q} order by 1,2,3,4) to '{T}B_grupos_glosa_pago.csv' (header)")

def tx(pre, w):
    return f"""count(*) filter(where {w}) {pre}_n_eventos, count(*) filter(where {w} and gg='com_glosa') {pre}_n_com_glosa,
 count(*) filter(where {w} and gg='com_glosa')::double/nullif(count(*) filter(where {w}),0) {pre}_taxa_glosa_numero,
 sum(inf) filter(where {w}) {pre}_soma_informado, sum(glosa) filter(where {w}) {pre}_soma_glosa,
 sum(glosa) filter(where {w})/nullif(sum(inf) filter(where {w}),0) {pre}_taxa_glosa_valor"""
TX = ",\n ".join(tx(p, w) for p, w in POP.items())
q = " union all ".join(f"select {r} recorte, {v}::varchar valor_recorte, {TX} from b group by {v}" for _,r,v in RECS)
c.sql(f"copy ({q} order by 1,2) to '{T}B_taxas_glosa.csv' (header)")

def ex(pre, w):
    return f"""select '{'principal' if pre=='p' else 's1'}' populacao, grupo, n, vol_media_informado, mediana_informado, ticket_medio_pago, mediana_pago, soma_informado, soma_pago, soma_glosa from (
 select 'pago_sem_glosa' grupo, count(*) n, avg(inf) vol_media_informado, median(inf) mediana_informado, avg(pago) ticket_medio_pago, median(pago) mediana_pago, sum(inf) soma_informado, sum(pago) soma_pago, sum(glosa) soma_glosa from b where {w} and gg='sem_glosa' and gp='pago_positivo'
 union all select 'pago_com_glosa', count(*), avg(inf), median(inf), avg(pago), median(pago), sum(inf), sum(pago), sum(glosa) from b where {w} and gg='com_glosa' and gp='pago_positivo'
 union all select 'com_glosa_todos', count(*), avg(inf), median(inf), avg(pago), median(pago), sum(inf), sum(pago), sum(glosa) from b where {w} and gg='com_glosa'
 union all select 'sem_glosa_todos', count(*), avg(inf), median(inf), avg(pago), median(pago), sum(inf), sum(pago), sum(glosa) from b where {w} and gg='sem_glosa'
 union all select 'todos_eventos', count(*), avg(inf), median(inf), avg(pago), median(pago), sum(inf), sum(pago), sum(glosa) from b where {w})"""
c.sql("create table r as "+" union all ".join(ex(p, w) for p, w in POP.items()))
c.sql(f"""copy (select populacao, grupo, n volume_eventos, vol_media_informado ticket_medio_informado, mediana_informado, ticket_medio_pago, mediana_pago,
 soma_informado, soma_pago, soma_glosa, soma_glosa/nullif(n,0) glosa_media_por_evento,
 n::double/sum(case when grupo='todos_eventos' then n end) over (partition by populacao) prop_dos_eventos
 from r order by populacao, case grupo when 'pago_sem_glosa' then 1 when 'pago_com_glosa' then 2 when 'com_glosa_todos' then 3 when 'sem_glosa_todos' then 4 else 5 end)
 to '{T}B_resumo_executivo.csv' (header)""")

# % glosado
def qq(pre, w):
    qs = [("p01",.01),("p05",.05),("p10",.10),("p25",.25),("p50",.5),("p75",.75),("p90",.90),("p95",.95),("p99",.99)]
    return ", ".join(f"quantile_cont(glosa/inf,{p}) filter(where {w}) {pre}_{n}" for n,p in qs) + \
        f", count(*) filter(where {w}) {pre}_n_eventos_com_glosa_inf_positivo, avg(glosa/inf) filter(where {w}) {pre}_media_pct_glosado, " \
        f"min(glosa/inf) filter(where {w}) {pre}_min, max(glosa/inf) filter(where {w}) {pre}_max"
base = "gg='com_glosa' and inf>0"
c.sql("create table g as select *, glosa/nullif(inf,0) pct from b where gg='com_glosa'")
c.sql(f"""copy (select 'total' recorte, 'todos' valor_recorte, {qq('p', base)}, {qq('s1', base+' and not inf1mi')} from b
 union all select 'PORTE', porte, {qq('p', base)}, {qq('s1', base+' and not inf1mi')} from b group by porte
 union all select 'NM_MODALIDADE', modalidade, {qq('p', base)}, {qq('s1', base+' and not inf1mi')} from b group by modalidade
 order by 1,2) to '{T}B_pct_glosado_quantis.csv' (header)""")
def fx(pre, w):
    return f"""select '{pre}' populacao, faixa, count(*) eventos, sum(glosa) soma_glosa, sum(inf) soma_informado from (
 select *, case when inf<=0 then 'x_informado_nao_positivo(pct indefinido)' when pct<0.01 then 'a_<1%' when pct<0.10 then 'b_1-10%' when pct<0.50 then 'c_10-50%'
   when pct<0.99 then 'd_50-99%' else 'e_>=99%' end faixa from g where {w}) group by faixa"""
c.sql(f"""copy (select populacao, faixa, eventos, eventos::double/sum(eventos) over (partition by populacao) prop_eventos_com_glosa, soma_glosa,
 soma_glosa/sum(soma_glosa) over (partition by populacao) prop_glosa, soma_informado from ({fx('principal','true')} union all {fx('s1','not inf1mi')})
 order by populacao, faixa) to '{T}B_pct_glosado_faixas.csv' (header)""")
cleanup_tmp('_tmp_a')
for f in ['B_resumo_executivo.csv','B_pct_glosado_faixas.csv']:
    print('==',f); print(open(T+f).read())
print(open(T+'B_taxas_glosa.csv').read()[:1200])
