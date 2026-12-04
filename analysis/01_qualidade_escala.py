"""Qualidade: detecta itens/eventos com valor informado em escala ~1000x o pago (assinatura achada no CSV oficial),
grava $GLOSA_DATA_DIR/derived/flags_evento.parquet (uma linha por evento) e tabelas de qualidade em results/tables/q*.csv.
Regras:
 R1 item_x1000: item com VL_ITEM_EVENTO_PAGO>0 e VL_ITEM_EVENTO_INFORMADO/VL_ITEM_EVENTO_PAGO entre 999 e 1001.
 R2 evento_escala: evento com pelo menos 1 item R1  -> classe 'valor informado não mensurável', fora de B-E.
 R3 todos_mult10: todos os itens com informado>0 são inteiros múltiplos de 10 (só diagnóstico, não exclui).
 F  fechado (ficha PDA 057): VL_EVENTO_PAGO + VL_EVENTO_GLOSA >= VL_EVENTO_INFORMADO - 1.
"""
import duckdb, os
from _paths import TABLES, FLAGS, duck_settings, register_views, cleanup_tmp
c=duckdb.connect(); c.sql(duck_settings('12GB', 10, '_tmp_q')); register_views(c, flags=False)
c.sql("create view cons as select * from cons_pq"); c.sql("create view det as select * from det_pq")
T=f'{TABLES}/'
c.sql(f"""copy (select round(log10(VL_ITEM_EVENTO_INFORMADO/VL_ITEM_EVENTO_PAGO))::int ordem_grandeza_inf_sobre_pago, count(*) itens,
  count(*) filter(where VL_ITEM_EVENTO_INFORMADO/VL_ITEM_EVENTO_PAGO between 0.999*power(10,round(log10(VL_ITEM_EVENTO_INFORMADO/VL_ITEM_EVENTO_PAGO))) and 1.001*power(10,round(log10(VL_ITEM_EVENTO_INFORMADO/VL_ITEM_EVENTO_PAGO)))) itens_razao_exata
  from det where VL_ITEM_EVENTO_PAGO>0 and VL_ITEM_EVENTO_INFORMADO>0 group by 1 order by 1) to '{T}q1_razao_item_inf_pago.csv' (header)""")
c.sql("""create temp table e as select ID_EVENTO_ATENCAO_SAUDE id,
 count(*) n_itens, count(*) filter(where VL_ITEM_EVENTO_INFORMADO is null) n_itens_sem_valor,
 count(*) filter(where VL_ITEM_EVENTO_PAGO>0 and VL_ITEM_EVENTO_INFORMADO/VL_ITEM_EVENTO_PAGO between 999 and 1001) n_item_x1000,
 count(*) filter(where VL_ITEM_EVENTO_INFORMADO>0) n_inf_pos, count(*) filter(where VL_ITEM_EVENTO_INFORMADO>0 and VL_ITEM_EVENTO_INFORMADO%10=0) n_mult10,
 sum(VL_ITEM_EVENTO_INFORMADO) det_inf, sum(VL_ITEM_EVENTO_PAGO) det_pago, sum(VL_ITEM_PAGO_FORNECEDOR) det_forn,
 max(IND_PACOTE) tem_pacote, max(IND_TABELA_PROPRIA) tem_tab_propria, max((CD_TABELA_REFERENCIA in ('90','98'))::int) tem_pacote_operadora,
 max((VL_ITEM_PAGO_FORNECEDOR>0)::int) tem_fornecedor
 from det group by 1""")
c.sql(f"""copy (select c.ID_EVENTO_ATENCAO_SAUDE, (e.n_item_x1000>0) evento_escala, (e.n_inf_pos>0 and e.n_mult10=e.n_inf_pos) todos_mult10,
 (c.VL_EVENTO_PAGO+c.VL_EVENTO_GLOSA >= c.VL_EVENTO_INFORMADO-1) fechado,
 e.n_itens, e.n_itens_sem_valor, e.n_item_x1000, e.det_inf, e.det_pago, e.det_forn, e.tem_pacote, e.tem_tab_propria, e.tem_pacote_operadora, e.tem_fornecedor
 from cons c left join e on e.id=c.ID_EVENTO_ATENCAO_SAUDE) to '{FLAGS}' (format parquet)""")
register_views(c); c.sql("create view f as select * from flags_pq")
c.sql("create view j as select c.*, f.* exclude (ID_EVENTO_ATENCAO_SAUDE) from cons c join f using (ID_EVENTO_ATENCAO_SAUDE)")
c.sql(f"""copy (select evento_escala, todos_mult10, count(*) eventos, sum(VL_EVENTO_INFORMADO) informado, sum(VL_EVENTO_PAGO) pago, sum(VL_EVENTO_GLOSA) glosa,
 count(*) filter(where VL_EVENTO_INFORMADO>=1e6) eventos_inf_1mi,
 avg((abs(VL_EVENTO_GLOSA-(VL_EVENTO_INFORMADO-VL_EVENTO_PAGO))<=0.01)::int) prop_glosa_igual_inf_menos_pago
 from j group by all order by all) to '{T}q2_classes_escala.csv' (header)""")
c.sql(f"""copy (select ANO_MES_EVENTO, PORTE, NM_MODALIDADE, count(*) eventos, count(*) filter(where evento_escala) eventos_escala,
 sum(VL_EVENTO_INFORMADO) informado, sum(VL_EVENTO_INFORMADO) filter(where evento_escala) informado_escala, sum(VL_EVENTO_GLOSA) glosa, sum(VL_EVENTO_GLOSA) filter(where evento_escala) glosa_escala,
 sum(VL_EVENTO_PAGO) pago, sum(VL_EVENTO_PAGO) filter(where evento_escala) pago_escala
 from j group by all order by all) to '{T}q3_escala_por_mes_porte_modalidade.csv' (header)""")
c.sql(f"""copy (select left(ID_EVENTO_ATENCAO_SAUDE::varchar,5) bloco_id, count(*) eventos, count(*) filter(where evento_escala) eventos_escala,
 round(avg(evento_escala::int),4) prop from j group by 1 having count(*) filter(where evento_escala)>0 order by eventos_escala desc) to '{T}q4_escala_por_bloco_id.csv' (header)""")
# cenários de taxa de glosa
c.sql(f"""copy (
 with s as (select *, VL_EVENTO_INFORMADO>=1e6 inf1mi from j)
 select cenario, count(*) eventos, sum(VL_EVENTO_INFORMADO) informado, sum(VL_EVENTO_PAGO) pago, sum(VL_EVENTO_GLOSA) glosa,
  sum(VL_EVENTO_GLOSA)/sum(VL_EVENTO_INFORMADO) taxa_glosa_valor, avg((VL_EVENTO_GLOSA>0)::int) taxa_glosa_eventos from (
  select '0 bruto (todos)' cenario, * from s
  union all select '1 sem evento_escala', * from s where not evento_escala
  union all select '2 sem evento_escala, sem preestabelecido', * from s where not evento_escala and LG_VALOR_PREESTABELECIDO=0
  union all select '3 = 2 e só fechados (ficha PDA 057)', * from s where not evento_escala and LG_VALOR_PREESTABELECIDO=0 and fechado
  union all select '4 = 1 e informado < 1 mi (sensibilidade)', * from s where not evento_escala and not inf1mi
 ) group by 1 order by 1) to '{T}q5_cenarios_taxa_glosa.csv' (header)""")
c.sql(f"""copy (select not evento_escala and VL_EVENTO_INFORMADO>=1e6 grande_sem_sinal, fechado, count(*) eventos, sum(VL_EVENTO_INFORMADO) informado, sum(VL_EVENTO_PAGO) pago, sum(VL_EVENTO_GLOSA) glosa
 from j where not evento_escala group by all order by all) to '{T}q6_grandes_sem_sinal.csv' (header)""")
# fatos de coerência DET x CONS
c.sql(f"""copy (select count(*) eventos, avg((abs(coalesce(det_inf,0)-VL_EVENTO_INFORMADO)<=1)::int) prop_det_inf_igual_cons,
 avg((abs(coalesce(det_pago,0)-VL_EVENTO_PAGO)<=1)::int) prop_det_pago_igual_cons,
 avg((abs(coalesce(det_pago,0)+coalesce(det_forn,0)-VL_EVENTO_PAGO)<=1)::int) filter(where det_forn>0) prop_pago_mais_forn_igual_cons_quando_forn,
 avg((abs(coalesce(det_pago,0)-VL_EVENTO_PAGO)<=1)::int) filter(where det_forn>0) prop_pago_igual_cons_quando_forn,
 count(*) filter(where n_itens_sem_valor>0) eventos_com_item_sem_valor
 from j) to '{T}q7_coerencia_det_cons.csv' (header)""")
cleanup_tmp('_tmp_q')
for f in sorted(os.listdir(T)):
    if f.startswith('q'): print('==',f); print(open(T+f).read()[:1500])
