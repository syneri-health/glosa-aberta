"""Análise D — Sensibilidade das taxas e tabelas de B (TISS hospitalar 2025, ANS).

Rodar: python analysis/12_D_sensibilidade.py   (duckdb + pandas; grava results/tables/D_*.csv)

BASE: eventos exceto R2 (flags_evento.evento_escala). Valores em R$ sem arredondamento.
REGRA DE OUTLIER (DEFINICOES.md + Emenda 1): evento outlier se
   (a) VL_EVENTO_INFORMADO > p99,9 do informado (calculado DEPOIS de retirar R2, sobre eventos com informado > 0; quantile_cont), ou
   (b) informado <= 0, ou (c) glosa > informado, ou (d) informado > 0 e pago > 2 × informado.
CENÁRIOS (coluna cenario)
  principal | s1 (principal sem informado >= R$ 1 mi) | sem_outliers (principal sem outliers pela regra acima)
  <base>_sem1 / <base>_sem2  = base restrita a ANO_MES_EVENTO 2025-01..06 / 2025-07..12, base em {principal, s1, sem_outliers}
  <base>_crit1pct = base com o critério "evento com glosa" trocado para glosa > 0 E glosa >= 1% do informado
     (grupos: com_glosa_ge1pct; glosa_abaixo_1pct = 0<glosa<1%; sem_glosa = glosa=0). Inclui informado<=0 com glosa>0 em ge1pct.
RECORTES: total, PORTE, NM_MODALIDADE.
ARQUIVOS
  D_cortes_outliers.csv   valor do corte p99,9 (cont e disc), nº de eventos-base, e por regra: eventos, Σ informado, Σ glosa, Σ pago
                          (regras podem se sobrepor; última linha 'qualquer_regra' = união).
  D_grupos_por_cenario.csv  tabela de B (grupo_glosa × grupo_pago, 'todos' = subtotal) por cenário e recorte: n_eventos, somas,
                          ticket_medio_informado, mediana_informado, ticket_medio_pago, mediana_pago.
  D_taxas_por_cenario.csv por cenário e recorte: n_eventos, n_com_glosa (definição do cenário), taxa_glosa_numero, soma_informado,
                          soma_glosa, taxa_glosa_valor (Σ glosa de todos os eventos / Σ informado), taxa_valor_glosa_ge1pct_apenas
                          (só cenários crit: Σ glosa dos eventos com glosa>=1% / Σ informado); deltas em pontos percentuais
                          (taxa − referência): delta_*_vs_principal_ano (referência = cenário principal, mesmo recorte, ano todo) e
                          delta_*_vs_base_ano (referência = a base do cenário — principal, s1 ou sem_outliers — ano todo, mesmo recorte).
                          Para cenários _crit1pct a referência é a base com o critério original (glosa>0).
"""
import duckdb, pandas as pd
from _paths import TABLES, duck_settings, register_views, cleanup_tmp
T = f'{TABLES}/'
c = duckdb.connect()
register_views(c)
c.sql(duck_settings('7GB', 6, '_tmp_a'))
c.sql("""create table b as select c.PORTE porte, c.NM_MODALIDADE modalidade, c.ANO_MES_EVENTO mes,
  c.VL_EVENTO_INFORMADO inf, c.VL_EVENTO_PAGO pago, c.VL_EVENTO_GLOSA glosa,
  (c.ANO_MES_EVENTO<='2025-06') sem1
  from cons_pq c join flags_pq f using (ID_EVENTO_ATENCAO_SAUDE)
  where not coalesce(f.evento_escala,false)""")
cont, disc, nbase = c.sql("select quantile_cont(inf,0.999), quantile_disc(inf,0.999), count(*) from b where inf>0").fetchone()
print('p99,9 cont', cont, 'disc', disc, 'n base', nbase)
cut = str(cont)
c.sql("alter table b add column out_a boolean; alter table b add column out_b boolean; alter table b add column out_c boolean; alter table b add column out_d boolean")
c.sql(f"update b set out_a = inf>{cut}, out_b = inf<=0, out_c = glosa>inf, out_d = (inf>0 and pago>2*inf)")
c.sql("alter table b add column outlier boolean"); c.sql("update b set outlier = out_a or out_b or out_c or out_d")
rows=[]
for nome,w in [('a_informado_acima_p99_9','out_a'),('b_informado_nao_positivo','out_b'),('c_glosa_maior_informado','out_c'),('d_pago_maior_2x_informado','out_d'),('qualquer_regra','outlier')]:
    r=c.sql(f"select count(*), sum(inf), sum(glosa), sum(pago) from b where {w}").fetchone(); rows.append((nome,)+r)
pd.DataFrame([('p99_9_continuo',cont,None,None,None),('p99_9_discreto',disc,None,None,None),('eventos_base_informado_positivo_apos_retirar_R2',nbase,None,None,None)]+rows,
  columns=['item','valor_ou_eventos','soma_informado','soma_glosa','soma_pago']).to_csv(T+'D_cortes_outliers.csv',index=False)

BASES = {'principal':'true','s1':'inf<1000000','sem_outliers':'not outlier'}
SC = []  # (cenario, base, where, crit, ref_base_cenario)
for bn,bw in BASES.items():
    SC += [(bn,bn,bw,False),(bn+'_sem1',bn,f"({bw}) and sem1",False),(bn+'_sem2',bn,f"({bw}) and not sem1",False),(bn+'_crit1pct',bn,bw,True)]
GG0 = "case when glosa>0 then 'com_glosa' when glosa=0 then 'sem_glosa' else 'glosa_negativa' end"
GG1 = "case when glosa>0 and glosa>=0.01*inf then 'com_glosa_ge1pct' when glosa>0 then 'glosa_abaixo_1pct' when glosa=0 then 'sem_glosa' else 'glosa_negativa' end"
GP = "case when pago>0 then 'pago_positivo' when pago=0 then 'pago_zero' else 'pago_negativo' end"
RECS = [("total","'todos'"),("PORTE","porte"),("NM_MODALIDADE","modalidade")]
G=[];X=[]
for cen,bn,w,crit in SC:
    gg = GG1 if crit else GG0
    com = "gg='com_glosa_ge1pct'" if crit else "gg='com_glosa'"
    c.sql(f"create or replace temp table s as select *, {gg} gg, {GP} gp from b where {w}")
    for rn,v in RECS:
        G.append(c.sql(f"""select '{cen}' cenario, '{rn}' recorte, {v}::varchar valor_recorte, coalesce(gg,'todos') grupo_glosa, coalesce(gp,'todos') grupo_pago,
          count(*) n_eventos, sum(inf) soma_informado, sum(pago) soma_pago, sum(glosa) soma_glosa, avg(inf) ticket_medio_informado, median(inf) mediana_informado,
          avg(pago) ticket_medio_pago, median(pago) mediana_pago from s group by grouping sets (({v},gg,gp),({v},gg),({v}))""").df())
        X.append(c.sql(f"""select '{cen}' cenario, '{bn}' base, '{rn}' recorte, {v}::varchar valor_recorte, count(*) n_eventos, count(*) filter(where {com}) n_com_glosa,
          count(*) filter(where {com})::double/count(*) taxa_glosa_numero, sum(inf) soma_informado, sum(glosa) soma_glosa, sum(glosa)/sum(inf) taxa_glosa_valor,
          {"sum(glosa) filter(where "+com+")/sum(inf)" if crit else "NULL::double"} taxa_valor_glosa_ge1pct_apenas from s group by {v}""").df())
g = pd.concat(G); g.sort_values(['cenario','recorte','valor_recorte','grupo_glosa','grupo_pago']).to_csv(T+'D_grupos_por_cenario.csv',index=False)
x = pd.concat(X)
key=['recorte','valor_recorte']
pr = x[x.cenario=='principal'][key+['taxa_glosa_numero','taxa_glosa_valor']].rename(columns={'taxa_glosa_numero':'r_pn','taxa_glosa_valor':'r_pv'})
bs = x[x.cenario==x.base][['base']+key+['taxa_glosa_numero','taxa_glosa_valor']].rename(columns={'taxa_glosa_numero':'b_n','taxa_glosa_valor':'b_v'})
x = x.merge(pr,on=key,how='left').merge(bs,on=['base']+key,how='left')
x['delta_numero_pp_vs_principal_ano']=(x.taxa_glosa_numero-x.r_pn)*100; x['delta_valor_pp_vs_principal_ano']=(x.taxa_glosa_valor-x.r_pv)*100
x['delta_numero_pp_vs_base_ano']=(x.taxa_glosa_numero-x.b_n)*100; x['delta_valor_pp_vs_base_ano']=(x.taxa_glosa_valor-x.b_v)*100
x=x.drop(columns=['r_pn','r_pv','b_n','b_v']).sort_values(['recorte','valor_recorte','cenario'])
x.to_csv(T+'D_taxas_por_cenario.csv',index=False)
cleanup_tmp('_tmp_a')
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
print(open(T+'D_cortes_outliers.csv').read())
print(x[x.recorte=='total'][['cenario','n_eventos','taxa_glosa_numero','taxa_glosa_valor','taxa_valor_glosa_ge1pct_apenas','delta_numero_pp_vs_principal_ano','delta_valor_pp_vs_principal_ano']].to_string())
