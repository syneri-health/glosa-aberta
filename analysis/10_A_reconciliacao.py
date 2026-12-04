"""Análise A — Reconciliação informado − pago − glosa (TISS hospitalar 2025, ANS).

Rodar: python analysis/10_A_reconciliacao.py   (duckdb; grava results/tables/A_*.csv)

POPULAÇÕES
  bruto     = todos os 8.004.199 eventos do CONS (sem remover nada).
  principal = bruto menos eventos R2 (flags_evento.evento_escala = item com informado/pago entre 999 e 1001).
  r2        = só os eventos R2 (o que sai do bruto).
  s1        = principal menos eventos com VL_EVENTO_INFORMADO >= 1.000.000 (sensibilidade S1 da Emenda 1).
Valores em R$ (DECIMAL), sem arredondamento. UF = UF_PRESTADOR; mês = ANO_MES_EVENTO.

ARQUIVOS
  A_reconciliacao_total.csv   uma linha por população (bruto, principal, r2, s1):
     eventos, soma_informado, soma_pago, soma_glosa, residuo = informado − pago − glosa,
     dif_inf_menos_pago = informado − pago, prop_dif_explicada_glosa = glosa / (informado − pago),
     eventos_fechados / prop_eventos_fechados (fechado = pago + glosa >= informado − 1),
     informado_fechado / prop_informado_fechado, prop_r2_do_bruto_* (só linha r2: parte do bruto).
  A_reconciliacao_uf_mes.csv  UF × mês, colunas com sufixo _bruto, _principal, _r2 e prop_r2_inf_bruto, prop_r2_glosa_bruto,
     prop_r2_eventos_bruto, residuo e prop_dif_explicada_glosa em bruto e principal, eventos_fechados_principal.
  A_cascata_total.csv         cascata do resíduo, por população (bruto: classe 0 = R2 vem primeiro; principal: sem classe 0):
     cada evento na PRIMEIRA classe que o pega, na ordem: (1) pago=0 e glosa=0; (2) LG_VALOR_PREESTABELECIDO=1;
     (3) evento com item IND_PACOTE=1 no DET; (4) evento com VL_ITEM_PAGO_FORNECEDOR>0 em algum item; (5) pago > informado;
     (6) restante. Colunas: eventos, eventos_residuo_diferente_zero, soma_informado, soma_residuo, residuo_positivo (Σ max(r,0)),
     residuo_negativo (Σ min(r,0)), prop_do_residuo_total_pop (soma_residuo da classe ÷ soma_residuo da população),
     prop_eventos, eventos_fechados, prop_fechados_na_classe.
  A_cascata_uf_mes.csv        a mesma cascata para a população principal, por UF × mês.
  A_pago0_glosa0_por_mes.csv  por mês: eventos com pago=0 e glosa=0 (e com informado>0), proporção, informado deles; bruto e principal
     (só descreve; a hipótese de maturação não é testada aqui).
  A_anomalias_por_mes.csv     por mês e população: eventos com glosa<0, glosa>informado, pago>informado, pago>2×informado (informado>0),
     informado<=0, pago<0 — eventos e valores (Σ da glosa/pago/informado nesses eventos).
  A_anomalias_total.csv       as mesmas contagens no total do ano, por população.
"""
import duckdb
from _paths import TABLES, duck_settings, register_views, cleanup_tmp
T = f'{TABLES}/'
c = duckdb.connect()
register_views(c)
c.sql(duck_settings('7GB', 6, '_tmp_a'))
c.sql("""create view j as select c.ID_EVENTO_ATENCAO_SAUDE id, c.UF_PRESTADOR uf, c.ANO_MES_EVENTO mes,
  c.VL_EVENTO_INFORMADO inf, c.VL_EVENTO_PAGO pago, c.VL_EVENTO_GLOSA glosa, c.LG_VALOR_PREESTABELECIDO preest,
  coalesce(f.evento_escala,false) r2, f.fechado, coalesce(f.tem_pacote,0) tem_pacote, coalesce(f.tem_fornecedor,0) tem_forn,
  (c.VL_EVENTO_INFORMADO - c.VL_EVENTO_PAGO - c.VL_EVENTO_GLOSA) res
  from cons_pq c left join flags_pq f using (ID_EVENTO_ATENCAO_SAUDE)""")
c.sql("""create view jp as select *, case
   when r2 then '0_evento_R2'
   when pago=0 and glosa=0 then '1_pago0_glosa0'
   when preest=1 then '2_preestabelecido'
   when tem_pacote=1 then '3_pacote'
   when tem_forn=1 then '4_fornecedor_direto'
   when pago>inf then '5_pago_maior_informado'
   else '6_restante' end classe from j""")
def cp(q, name):
    c.sql(f"copy ({q}) to '{T}{name}' (header)")
# populações como UNION: nome, filtro
POPS = [("bruto","true"),("principal","not r2"),("r2","r2"),("s1","not r2 and inf<1000000")]
def union(pops, cols="*"):
    return " union all ".join(f"select '{n}' populacao, {cols} from jp where {w}" for n,w in pops)

cp(f"""select populacao, count(*) eventos, sum(inf) soma_informado, sum(pago) soma_pago, sum(glosa) soma_glosa, sum(res) residuo,
 sum(inf-pago) dif_inf_menos_pago, sum(glosa)/nullif(sum(inf-pago),0) prop_dif_explicada_glosa,
 count(*) filter(where fechado) eventos_fechados, count(*) filter(where fechado)::double/count(*) prop_eventos_fechados,
 sum(inf) filter(where fechado) informado_fechado, sum(inf) filter(where fechado)/nullif(sum(inf),0) prop_informado_fechado,
 sum(glosa)/nullif(sum(inf),0) taxa_glosa_valor
 from ({union(POPS)}) group by 1 order by case populacao when 'bruto' then 1 when 'principal' then 2 when 'r2' then 3 else 4 end""", 'A_reconciliacao_total.csv')

cp("""select uf, mes,
 count(*) eventos_bruto, sum(inf) informado_bruto, sum(pago) pago_bruto, sum(glosa) glosa_bruto, sum(res) residuo_bruto,
 sum(glosa)/nullif(sum(inf-pago),0) prop_dif_explicada_glosa_bruto,
 count(*) filter(where not r2) eventos_principal, sum(inf) filter(where not r2) informado_principal, sum(pago) filter(where not r2) pago_principal,
 sum(glosa) filter(where not r2) glosa_principal, sum(res) filter(where not r2) residuo_principal,
 sum(glosa) filter(where not r2)/nullif(sum(inf-pago) filter(where not r2),0) prop_dif_explicada_glosa_principal,
 count(*) filter(where r2) eventos_r2, sum(inf) filter(where r2) informado_r2, sum(pago) filter(where r2) pago_r2, sum(glosa) filter(where r2) glosa_r2,
 count(*) filter(where r2)::double/count(*) prop_r2_eventos_bruto,
 sum(inf) filter(where r2)/nullif(sum(inf),0) prop_r2_inf_bruto, sum(glosa) filter(where r2)/nullif(sum(glosa),0) prop_r2_glosa_bruto,
 count(*) filter(where not r2 and fechado) eventos_fechados_principal
 from j group by all order by all""", 'A_reconciliacao_uf_mes.csv')

CASC = """eventos, eventos_residuo_dif_zero, soma_informado, soma_residuo, residuo_positivo, residuo_negativo"""
def casc(keys):
    k = (", ".join(keys)+", ") if keys else ""
    g = (", ".join(keys)+", ") if keys else ""
    return f"""select {k}populacao, classe, count(*) eventos, count(*) filter(where res<>0) eventos_residuo_dif_zero,
     sum(inf) soma_informado, sum(res) soma_residuo, sum(greatest(res,0)) residuo_positivo, sum(least(res,0)) residuo_negativo,
     sum(res)/nullif(sum(sum(res)) over (partition by {g}populacao),0) prop_do_residuo_total_pop,
     count(*)::double/sum(count(*)) over (partition by {g}populacao) prop_eventos,
     count(*) filter(where fechado) eventos_fechados, count(*) filter(where fechado)::double/count(*) prop_fechados_na_classe
     from ({{u}}) group by {g}populacao, classe order by {g}populacao, classe"""
cp(casc([]).replace("{u}", union([("bruto","true"),("principal","not r2")])), 'A_cascata_total.csv')
cp(casc(['uf','mes']).replace("{u}", union([("principal","not r2")])), 'A_cascata_uf_mes.csv')

cp(f"""select mes, populacao, count(*) eventos, count(*) filter(where pago=0 and glosa=0) eventos_pago0_glosa0,
 count(*) filter(where pago=0 and glosa=0)::double/count(*) prop_pago0_glosa0,
 count(*) filter(where pago=0 and glosa=0 and inf>0) eventos_pago0_glosa0_inf_positivo,
 sum(inf) filter(where pago=0 and glosa=0) informado_pago0_glosa0, sum(inf) informado_total,
 sum(inf) filter(where pago=0 and glosa=0)/nullif(sum(inf),0) prop_informado_pago0_glosa0,
 count(*) filter(where pago=0 and glosa=0 and preest=0) eventos_pago0_glosa0_nao_preest
 from ({union([("bruto","true"),("principal","not r2")])}) group by all order by populacao, mes""", 'A_pago0_glosa0_por_mes.csv')

ANOM = """count(*) eventos, count(*) filter(where glosa<0) ev_glosa_neg, sum(glosa) filter(where glosa<0) glosa_nos_ev_glosa_neg,
 count(*) filter(where glosa>inf) ev_glosa_maior_informado, sum(glosa) filter(where glosa>inf) glosa_nos_ev_glosa_maior_inf,
 sum(inf) filter(where glosa>inf) inf_nos_ev_glosa_maior_inf,
 count(*) filter(where pago>inf) ev_pago_maior_informado, sum(pago) filter(where pago>inf) pago_nos_ev_pago_maior_inf,
 sum(inf) filter(where pago>inf) inf_nos_ev_pago_maior_inf,
 count(*) filter(where inf>0 and pago>2*inf) ev_pago_maior_2x_informado,
 count(*) filter(where inf<=0) ev_informado_nao_positivo, count(*) filter(where pago<0) ev_pago_neg,
 count(*) filter(where pago+glosa>inf+1) ev_pago_mais_glosa_excede_inf_mais_1"""
cp(f"select mes, populacao, {ANOM} from ({union([('bruto','true'),('principal','not r2')])}) group by all order by populacao, mes", 'A_anomalias_por_mes.csv')
cp(f"select populacao, {ANOM} from ({union(POPS)}) group by all order by populacao", 'A_anomalias_total.csv')
cleanup_tmp('_tmp_a')
for f in ['A_reconciliacao_total.csv','A_cascata_total.csv','A_anomalias_total.csv']:
    print('==',f); print(open(T+f).read())
