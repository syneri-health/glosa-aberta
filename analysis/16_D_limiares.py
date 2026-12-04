"""Análise D (rodada 3) — limiares de informado, eventos >= R$ 1 mi, taxa por UF e peso de pacotes (TISS hospitalar 2025, ANS).

Rodar: python analysis/16_D_limiares.py   (duckdb + pandas; memory_limit 7GB, threads 6)
POPULAÇÃO: principal = eventos exceto R2 (flags_evento.evento_escala). S1 = principal com informado < R$ 1.000.000. Semestre 1 = ANO_MES_EVENTO <= 2025-06. Corte "X": exclui informado >= X.
ARQUIVOS
  D_limiares_informado.csv     corte (250 mil, 500 mil, 1 mi, 2 mi, 5 mi, 10 mi, sem_corte) × semestre (ano, 1, 2): eventos_populacao, eventos_excluidos,
      soma_informado_excluido, soma_glosa_excluida, prop_glosa_excluida_do_total (da população/semestre), eventos_restantes, soma_informado/soma_glosa restantes,
      taxa_glosa_valor = Σ glosa/Σ informado restantes, taxa_glosa_numero = eventos com glosa>0/eventos restantes.
  D_eventos_ge1mi_glosa99.csv  eventos do principal com informado >= R$ 1 mi, em dois grupos: glosa99 (glosa >= 99% do informado) e glosa_lt99 (glosa < 99%).
      Linhas: dimensao ('total','semestre','mes','porte_x_modalidade','bloco_id_74139' [sim/nao, 5 primeiros dígitos do ID]) × valor × grupo: n_eventos, soma_informado,
      soma_glosa, prop_glosa_do_principal (Σ glosa do grupo/Σ glosa do principal inteiro), prop_eventos_do_grupo (dentro do grupo, para dimensões de quebra).
  D_taxa_por_uf_principal_s1.csv  por UF_PRESTADOR: principal e S1 (eventos, Σ informado, Σ glosa, taxa em valor), eventos >= 1 mi, maior_glosa_evento_principal,
      participacao_maior_evento_na_glosa_uf (maior glosa de um evento ÷ Σ glosa da UF no principal), flag_1_evento_maior_50pct_da_glosa (>0,5), idem S1.
  D_pago0_glosa0_s1.csv        eventos com pago=0 e glosa=0: n, Σ informado, média e mediana do informado, proporção dos eventos, principal × S1.
  B_peso_tabela98_s1.csv       itens do DET (valor informado do item) de eventos SEM glosa e COM glosa: Σ informado do item em tabelas 90/98 (pacotes de operadora)
      ÷ Σ informado de todos os itens, e nº de eventos com algum item 90/98; principal × S1. Itens sem valor (nulo) ficam fora das somas.
"""
import duckdb, pandas as pd
from _paths import TABLES, duck_settings, register_views, cleanup_tmp
T = f'{TABLES}/'
c = duckdb.connect(); c.sql(duck_settings('7GB', 6, '_tmp_a')); register_views(c)
c.sql("""create table e as select c.ID_EVENTO_ATENCAO_SAUDE id, c.UF_PRESTADOR uf, c.PORTE porte, c.NM_MODALIDADE modalidade, c.ANO_MES_EVENTO mes,
 case when c.ANO_MES_EVENTO<='2025-06' then 1 else 2 end sem, c.VL_EVENTO_INFORMADO inf, c.VL_EVENTO_PAGO pago, c.VL_EVENTO_GLOSA glosa,
 (left(c.ID_EVENTO_ATENCAO_SAUDE::varchar,5)='74139') b74139
 from cons_pq c join flags_pq f using (ID_EVENTO_ATENCAO_SAUDE) where not coalesce(f.evento_escala,false)""")
# (a)
cuts = [('250_mil',250000),('500_mil',500000),('1_mi',1000000),('2_mi',2000000),('5_mi',5000000),('10_mi',10000000),('sem_corte',None)]
qs=[]
for nome,v in cuts:
    ex = f"inf>={v}" if v else "false"
    for sn,sw in [('ano','true'),('1','sem=1'),('2','sem=2')]:
        qs.append(f"""select '{nome}' corte, {v if v else 'NULL'}::double corte_valor, '{sn}' semestre, count(*) eventos_populacao, count(*) filter(where {ex}) eventos_excluidos,
          sum(inf) filter(where {ex}) soma_informado_excluido, sum(glosa) filter(where {ex}) soma_glosa_excluida,
          sum(glosa) filter(where {ex})/sum(glosa) prop_glosa_excluida_do_total, count(*) filter(where not ({ex})) eventos_restantes,
          sum(inf) filter(where not ({ex})) soma_informado_restante, sum(glosa) filter(where not ({ex})) soma_glosa_restante,
          sum(glosa) filter(where not ({ex}))/sum(inf) filter(where not ({ex})) taxa_glosa_valor,
          count(*) filter(where not ({ex}) and glosa>0)::double/count(*) filter(where not ({ex})) taxa_glosa_numero from e where {sw}""")
c.sql(f"copy ({' union all '.join(qs)}) to '{T}D_limiares_informado.csv' (header)")
# (b)
c.sql("create table g as select *, case when glosa>=0.99*inf then 'glosa99' else 'glosa_lt99' end grp from e where inf>=1000000")
tot_glosa = c.sql("select sum(glosa) from e").fetchone()[0]
parts=[]
for dim,val in [('total',"'todos'"),('semestre','sem::varchar'),('mes','mes'),('porte_x_modalidade',"porte||' | '||modalidade"),('bloco_id_74139',"case when b74139 then 'sim' else 'nao' end")]:
    parts.append(f"""select '{dim}' dimensao, {val} valor, grp grupo, count(*) n_eventos, sum(inf) soma_informado, sum(glosa) soma_glosa from g group by 1,2,3""")
c.sql(f"copy (select *, soma_glosa/{tot_glosa} prop_glosa_do_principal, n_eventos::double/sum(n_eventos) over (partition by dimensao, grupo) prop_eventos_do_grupo from ({' union all '.join(parts)}) order by 1,3,2) to '{T}D_eventos_ge1mi_glosa99.csv' (header)")
# (c)
c.sql(f"""copy (select uf, count(*) p_eventos, sum(inf) p_soma_informado, sum(glosa) p_soma_glosa, sum(glosa)/sum(inf) p_taxa_glosa_valor,
 count(*) filter(where inf>=1000000) eventos_ge1mi, max(glosa) maior_glosa_evento_principal, max(glosa)/nullif(sum(glosa),0) participacao_maior_evento_na_glosa_uf,
 (max(glosa)/nullif(sum(glosa),0)>0.5) flag_1_evento_maior_50pct_da_glosa,
 count(*) filter(where inf<1000000) s1_eventos, sum(inf) filter(where inf<1000000) s1_soma_informado, sum(glosa) filter(where inf<1000000) s1_soma_glosa,
 sum(glosa) filter(where inf<1000000)/sum(inf) filter(where inf<1000000) s1_taxa_glosa_valor,
 max(glosa) filter(where inf<1000000) s1_maior_glosa_evento, max(glosa) filter(where inf<1000000)/nullif(sum(glosa) filter(where inf<1000000),0) s1_participacao_maior_evento_na_glosa_uf,
 (max(glosa) filter(where inf<1000000)/nullif(sum(glosa) filter(where inf<1000000),0)>0.5) s1_flag_1_evento_maior_50pct_da_glosa
 from e group by uf order by uf) to '{T}D_taxa_por_uf_principal_s1.csv' (header)""")
# (d)
def p0(pop,w):
    return f"""select '{pop}' populacao, count(*) eventos_populacao, count(*) filter(where pago=0 and glosa=0) n_pago0_glosa0, count(*) filter(where pago=0 and glosa=0)::double/count(*) prop_eventos,
      sum(inf) filter(where pago=0 and glosa=0) soma_informado, avg(inf) filter(where pago=0 and glosa=0) media_informado, median(inf) filter(where pago=0 and glosa=0) mediana_informado,
      sum(inf) filter(where pago=0 and glosa=0)/sum(inf) prop_do_informado_da_populacao from e where {w}"""
c.sql(f"copy ({p0('principal','true')} union all {p0('s1','inf<1000000')}) to '{T}D_pago0_glosa0_s1.csv' (header)")
c.sql("""create table di as select ID_EVENTO_ATENCAO_SAUDE id, sum(VL_ITEM_EVENTO_INFORMADO) inf_det, sum(VL_ITEM_EVENTO_INFORMADO) filter(where CD_TABELA_REFERENCIA in ('90','98')) inf_pac,
 count(*) filter(where CD_TABELA_REFERENCIA in ('90','98')) n_itens_pac from det_pq group by 1""")
def pw(pop,w):
    return f"""select '{pop}' populacao, case when glosa>0 then 'com_glosa' else 'sem_glosa' end grupo, count(*) eventos, count(*) filter(where n_itens_pac>0) eventos_com_item_tab_90_98,
      sum(inf_det) soma_informado_itens, sum(inf_pac) soma_informado_itens_tab_90_98, sum(inf_pac)/sum(inf_det) prop_informado_itens_tab_90_98
      from e join di using (id) where {w} group by 2"""
c.sql(f"copy ({pw('principal','true')} union all {pw('s1','inf<1000000')} order by 1,2) to '{T}B_peso_tabela98_s1.csv' (header)")
cleanup_tmp('_tmp_a')
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
a=pd.read_csv(T+'D_limiares_informado.csv'); print(a[['corte','semestre','eventos_excluidos','soma_glosa_excluida','taxa_glosa_valor','taxa_glosa_numero']].to_string())
b=pd.read_csv(T+'D_eventos_ge1mi_glosa99.csv'); print(b[b.dimensao.isin(['total','semestre','bloco_id_74139'])].to_string())
u=pd.read_csv(T+'D_taxa_por_uf_principal_s1.csv'); print(u[['uf','p_taxa_glosa_valor','s1_taxa_glosa_valor','eventos_ge1mi','participacao_maior_evento_na_glosa_uf','flag_1_evento_maior_50pct_da_glosa']].to_string())
print(open(T+'D_pago0_glosa0_s1.csv').read()); print(open(T+'B_peso_tabela98_s1.csv').read())
