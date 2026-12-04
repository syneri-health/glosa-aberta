"""Análise C - curva ABC de itens do DET (chave = CD_TABELA_REFERENCIA + CD_PROCEDIMENTO), TISS hospitalar 2025.

População: itens do DET de eventos SEM R2 (Emenda 1: evento_escala = falso) e com VL_ITEM_EVENTO_INFORMADO não nulo.
Itens com valor nulo (informado e pago nulos) são contados à parte (C_00_populacao.csv) e ficam fora das somas.
Classes: itens ordenados por valor decrescente (desempate por tabela, código); A = chaves com % acumulado
(inclusive) <= 80%; B = > 80% e <= 95%; C = resto. A chave que cruza 80% entra em B (leitura literal de
"até 80%"). O % usa como denominador a soma das chaves com valor > 0; chaves com valor <= 0 caem em C
(contadas em n_chaves_sem_valor_positivo).

O QUE CADA CRITÉRIO MEDE E NÃO MEDE (DEFINICOES.md):
 Critério 1 (exposição): Σ VL_ITEM_EVENTO_INFORMADO por chave, separado em itens de eventos com glosa
   (VL_EVENTO_GLOSA > 0) e sem glosa (= 0). Mede ONDE ESTÁ O VALOR COBRADO nos eventos que sofreram alguma
   glosa. NÃO mede a glosa do item (o DET não tem glosa por item); todo item de um evento com glosa conta,
   mesmo que a glosa do evento seja ínfima. Sensibilidade c1_com_ge1pct: eventos com glosa >= 1% do informado.
 Critério 2 (diferença no item): só itens com VL_ITEM_EVENTO_PAGO > 0; d = informado - pago do item.
   Reporta-se Σ max(d,0) (curva ABC) e Σ d líquida (ao lado). Mede quanto o pago do item ficou abaixo do
   cobrado; NÃO prova que a diferença seja glosa (pode ser tabela, negociação, quantidade, pacote).
   Itens com pago = 0 ficam fora. Interpretável porque os valores do item são totais (Emenda 1, q7).

Regra do critério "glosa >= 1% do informado" (g1pct): VL_EVENTO_GLOSA >= 0,01 x VL_EVENTO_INFORMADO E informado > 0.
Eventos com informado <= 0 e glosa > 0 são, portanto, EXCLUÍDOS da sensibilidade (mas entram em c1_com, que só exige
glosa > 0); a contagem está em C_02b (colunas eventos_*_informado_nao_positivo). O D, que não aplica essa exigência
de informado > 0, pode contar eventos a mais.
S1 também está em C_03 (colunas s1_*) e C_06 (colunas s1_*), acrescentadas ao final.
Cenários: principal; sem_tratamento (exclui itens com IND_TABELA_PROPRIA=1, tabelas 90/98, IND_PACOTE=1 e todos
os itens de eventos com LG_VALOR_PREESTABELECIDO=1); S1 (principal + exclui eventos com VL_EVENTO_INFORMADO >=
R$ 1.000.000). Rótulos TUSS são acrescentados por 21_C_rotulos.py (só nome; não entra em cálculo).
Todos os CSVs: results/tables/C_*.csv. Executar a partir de qualquer pasta: python analysis/20_C_abc.py
"""
import duckdb, os, shutil
import pandas as pd

from _paths import TABLES, TMP as _TMP, duck_settings, register_views
T = f'{TABLES}/'
TMP = str(_TMP / '_tmp_c')
os.makedirs(TMP, exist_ok=True)
c = duckdb.connect(f'{TMP}/c.duckdb')
c.sql(duck_settings('7GB', 6, '_tmp_c'))
register_views(c)

def out(sql, name):
    c.sql(f"copy ({sql}) to '{T}{name}' (header)")

# ---------- população ----------
c.sql("""create or replace table it as select d.CD_TABELA_REFERENCIA tab, d.CD_PROCEDIMENTO cod,
 d.VL_ITEM_EVENTO_INFORMADO inf, d.VL_ITEM_EVENTO_PAGO pago, d.IND_PACOTE pac, d.IND_TABELA_PROPRIA prop,
 d.ID_EVENTO_ATENCAO_SAUDE id, c.VL_EVENTO_GLOSA g, c.VL_EVENTO_INFORMADO einf, c.LG_VALOR_PREESTABELECIDO prees
 from det_pq d join cons_pq c using (ID_EVENTO_ATENCAO_SAUDE)
 join flags_pq f using (ID_EVENTO_ATENCAO_SAUDE)
 where not coalesce(f.evento_escala,false) and d.VL_ITEM_EVENTO_INFORMADO is not null""")
c.sql("""create or replace view itx as select *, (coalesce(prop,0)=1) f_prop, (tab in ('90','98')) f_9098, (coalesce(pac,0)=1) f_pac,
 (coalesce(prees,0)=1) f_prees,
 (coalesce(prop,0)=1 or tab in ('90','98') or coalesce(pac,0)=1 or coalesce(prees,0)=1) f_qualquer,
 (g>=0.01*einf and einf>0) g1pct from it""")

out("""
with d as (select d.*, c.ID_EVENTO_ATENCAO_SAUDE cid, c.VL_EVENTO_GLOSA g, f.evento_escala esc
  from det_pq d left join cons_pq c using (ID_EVENTO_ATENCAO_SAUDE)
  left join flags_pq f using (ID_EVENTO_ATENCAO_SAUDE))
select etapa, itens, eventos, informado, pago from (
 select 1 o,'DET total (itens)' etapa,count(*) itens,count(distinct ID_EVENTO_ATENCAO_SAUDE) eventos,sum(VL_ITEM_EVENTO_INFORMADO) informado,sum(VL_ITEM_EVENTO_PAGO) pago from d
 union all select 2,'sem evento correspondente no CONS',count(*),count(distinct ID_EVENTO_ATENCAO_SAUDE),sum(VL_ITEM_EVENTO_INFORMADO),sum(VL_ITEM_EVENTO_PAGO) from d where cid is null
 union all select 3,'itens de eventos R2 (fora)',count(*),count(distinct ID_EVENTO_ATENCAO_SAUDE),sum(VL_ITEM_EVENTO_INFORMADO),sum(VL_ITEM_EVENTO_PAGO) from d where cid is not null and coalesce(esc,false)
 union all select 4,'itens de eventos sem R2, informado nulo (à parte)',count(*),count(distinct ID_EVENTO_ATENCAO_SAUDE),sum(VL_ITEM_EVENTO_INFORMADO),sum(VL_ITEM_EVENTO_PAGO) from d where cid is not null and not coalesce(esc,false) and VL_ITEM_EVENTO_INFORMADO is null
 union all select 5,'itens de eventos sem R2, informado nulo mas pago não nulo',count(*),count(distinct ID_EVENTO_ATENCAO_SAUDE),sum(VL_ITEM_EVENTO_INFORMADO),sum(VL_ITEM_EVENTO_PAGO) from d where cid is not null and not coalesce(esc,false) and VL_ITEM_EVENTO_INFORMADO is null and VL_ITEM_EVENTO_PAGO is not null
 union all select 6,'POPULAÇÃO (sem R2, informado não nulo)',count(*),count(distinct ID_EVENTO_ATENCAO_SAUDE),sum(VL_ITEM_EVENTO_INFORMADO),sum(VL_ITEM_EVENTO_PAGO) from d where cid is not null and not coalesce(esc,false) and VL_ITEM_EVENTO_INFORMADO is not null
 union all select 7,'  população: evento com glosa (>0)',count(*),count(distinct ID_EVENTO_ATENCAO_SAUDE),sum(VL_ITEM_EVENTO_INFORMADO),sum(VL_ITEM_EVENTO_PAGO) from d where cid is not null and not coalesce(esc,false) and VL_ITEM_EVENTO_INFORMADO is not null and g>0
 union all select 8,'  população: evento sem glosa (=0)',count(*),count(distinct ID_EVENTO_ATENCAO_SAUDE),sum(VL_ITEM_EVENTO_INFORMADO),sum(VL_ITEM_EVENTO_PAGO) from d where cid is not null and not coalesce(esc,false) and VL_ITEM_EVENTO_INFORMADO is not null and g=0
 union all select 9,'  população: glosa nula ou negativa',count(*),count(distinct ID_EVENTO_ATENCAO_SAUDE),sum(VL_ITEM_EVENTO_INFORMADO),sum(VL_ITEM_EVENTO_PAGO) from d where cid is not null and not coalesce(esc,false) and VL_ITEM_EVENTO_INFORMADO is not null and (g is null or g<0)
 union all select 10,'  população: informado negativo',count(*),count(distinct ID_EVENTO_ATENCAO_SAUDE),sum(VL_ITEM_EVENTO_INFORMADO),sum(VL_ITEM_EVENTO_PAGO) from d where cid is not null and not coalesce(esc,false) and VL_ITEM_EVENTO_INFORMADO<0
 union all select 11,'  população: pago nulo (informado não nulo)',count(*),count(distinct ID_EVENTO_ATENCAO_SAUDE),sum(VL_ITEM_EVENTO_INFORMADO),sum(VL_ITEM_EVENTO_PAGO) from d where cid is not null and not coalesce(esc,false) and VL_ITEM_EVENTO_INFORMADO is not null and VL_ITEM_EVENTO_PAGO is null
 union all select 12,'  população: pago = 0 (fora do critério 2)',count(*),count(distinct ID_EVENTO_ATENCAO_SAUDE),sum(VL_ITEM_EVENTO_INFORMADO),sum(VL_ITEM_EVENTO_PAGO) from d where cid is not null and not coalesce(esc,false) and VL_ITEM_EVENTO_INFORMADO is not null and VL_ITEM_EVENTO_PAGO=0
 union all select 13,'  população: pago < 0 (fora do critério 2)',count(*),count(distinct ID_EVENTO_ATENCAO_SAUDE),sum(VL_ITEM_EVENTO_INFORMADO),sum(VL_ITEM_EVENTO_PAGO) from d where cid is not null and not coalesce(esc,false) and VL_ITEM_EVENTO_INFORMADO is not null and VL_ITEM_EVENTO_PAGO<0
 union all select 14,'  população: pago > 0 (critério 2)',count(*),count(distinct ID_EVENTO_ATENCAO_SAUDE),sum(VL_ITEM_EVENTO_INFORMADO),sum(VL_ITEM_EVENTO_PAGO) from d where cid is not null and not coalesce(esc,false) and VL_ITEM_EVENTO_INFORMADO is not null and VL_ITEM_EVENTO_PAGO>0
) order by o""", 'C_00_populacao.csv')

# ---------- construção das curvas ----------
CEN = {'principal': 'true', 'sem_tratamento': 'not f_qualquer', 'S1': 'coalesce(einf,0)<1000000',
       'sem_trat_sem63': "not f_qualquer and tab<>'63'"}
CUR = {  # nome: (filtro de item, expressão do valor, extras)
 'c1_com': ('g>0', 'inf', ''),
 'c1_sem': ('g=0', 'inf', ''),
 'c1_com_ge1pct': ('g1pct', 'inf', ''),
 'c2_pos': ('pago>0', 'greatest(inf-pago,0)', ', sum(inf-pago) v_liquida, sum(greatest(inf-pago,0)) filter(where g>0) v_pos_eventos_com_glosa'),
}
BUILDS = [(k, 'principal') for k in CUR] + [(k, cen) for k in ('c1_com', 'c1_sem', 'c2_pos') for cen in ('sem_tratamento', 'S1', 'sem_trat_sem63')]

def build(cur, cen):
    f, v, ex = CUR[cur]
    name = f"cv_{cur}__{cen}"
    c.sql(f"""create or replace table {name} as
     with k as (select tab, cod, sum({v}) v, count(*) n_itens {ex} from itx where ({f}) and ({CEN[cen]}) group by 1,2),
     t as (select *, sum(case when v>0 then v end) over () tot_pos from k)
     select tab, cod, v, n_itens {', v_liquida, v_pos_eventos_com_glosa' if ex else ''}, tot_pos,
      row_number() over (order by v desc, tab, cod) posto,
      case when v>0 then sum(v) over (order by v desc, tab, cod rows unbounded preceding)/tot_pos else 1.0 end pct_acum,
      v/tot_pos pct
     from t""")
    c.sql(f"""alter table {name} add column classe varchar; update {name} set classe = case when v<=0 then 'C' when pct_acum<=0.80 then 'A' when pct_acum<=0.95 then 'B' else 'C' end""")
    return name

for cur, cen in BUILDS:
    build(cur, cen)

# ---------- 1. classes ----------
parts = []
for cur, cen in BUILDS:
    n = f"cv_{cur}__{cen}"
    liq = "sum(v_liquida)" if cur == 'c2_pos' else "null"
    parts.append(f"""select '{cur}' curva, '{cen}' cenario, classe, count(*) n_chaves, sum(v) valor, sum(v)/max(tot_pos) pct_valor,
      sum(n_itens) n_itens, {liq} valor_liquido, count(*) filter(where v<=0) n_chaves_sem_valor_positivo, max(tot_pos) total_valor_positivo
      from {n} group by classe""")
out(" union all ".join(parts) + " order by curva, cenario, classe", 'C_01_classes.csv')

# ---------- 2/3. top 50 (principal), com n_eventos ----------
parts = []
for cur in CUR:
    n = f"cv_{cur}__principal"; f = CUR[cur][0]
    liq = "t.v_liquida" if cur == 'c2_pos' else "null"
    pcg = "t.v_pos_eventos_com_glosa" if cur == 'c2_pos' else "null"
    parts.append(f"""select '{cur}' curva, t.posto, t.tab tabela, t.cod codigo, t.v valor, t.pct pct_valor, t.pct_acum, t.classe, t.n_itens,
      e.n n_eventos, {liq} valor_liquido, {pcg} valor_pos_em_eventos_com_glosa
      from {n} t join (select i.tab, i.cod, count(distinct i.id) n from itx i join {n} u on u.tab=i.tab and u.cod=i.cod and u.posto<=50
        where ({f}) group by 1,2) e on e.tab=t.tab and e.cod=t.cod where t.posto<=50""")
out(" union all ".join(parts) + " order by curva, posto", 'C_02_top50.csv')

# sensibilidade >=1% (c1_com vs c1_com_ge1pct)
out("""
with a as (select * from cv_c1_com__principal), b as (select * from cv_c1_com_ge1pct__principal),
 ev as (select count(distinct id) eventos, count(*) itens, sum(inf) valor from itx where g>0),
 ev1 as (select count(distinct id) eventos, count(*) itens, sum(inf) valor from itx where g1pct)
select (select eventos from ev) eventos_com_glosa, (select eventos from ev1) eventos_glosa_ge1pct,
 (select itens from ev) itens_com_glosa, (select itens from ev1) itens_ge1pct,
 (select valor from ev) inf_itens_com_glosa, (select valor from ev1) inf_itens_ge1pct,
 (select count(*) from a where classe='A') n_A_com_glosa, (select count(*) from b where classe='A') n_A_ge1pct,
 (select count(*) from a join b using (tab,cod) where a.classe='A' and b.classe='A') n_A_comuns,
 (select sum(a.v) from a join b using (tab,cod) where a.classe='A' and b.classe='A')/(select sum(v) from a where classe='A') pct_valor_A_com_glosa_nos_A_comuns,
 (select count(*) from a join b using (tab,cod) where a.posto<=10 and b.posto<=10) top10_comuns,
 (select count(*) from a join b using (tab,cod) where a.posto<=50 and b.posto<=50) top50_comuns,
 (select count(distinct id) from itx where g>0 and einf<=0) eventos_glosa_pos_informado_nao_positivo_na_populacao,
 (select count(*) from itx where g>0 and einf<=0) itens_desses_eventos,
 (select sum(inf) from itx where g>0 and einf<=0) inf_itens_desses_eventos,
 (select count(*) from cons_pq c join flags_pq f using (ID_EVENTO_ATENCAO_SAUDE) where not coalesce(f.evento_escala,false) and c.VL_EVENTO_GLOSA>0 and c.VL_EVENTO_INFORMADO<=0) eventos_cons_glosa_pos_informado_nao_positivo_sem_R2""", 'C_02b_sensibilidade_ge1pct.csv')

# ---------- 4. tratamento à parte ----------
G = {'IND_TABELA_PROPRIA=1': 'f_prop', 'tabelas 90/98': 'f_9098', 'IND_PACOTE=1': 'f_pac',
     'evento com LG_VALOR_PREESTABELECIDO=1': 'f_prees', 'QUALQUER dos quatro': 'f_qualquer', 'TOTAL da população': 'true'}
parts = []
for lab, fl in G.items():
    parts.append(f"""select '{lab}' grupo, count(*) itens, count(distinct id) eventos,
     sum(inf) filter(where g>0) c1_com_valor, sum(inf) filter(where g=0) c1_sem_valor,
     sum(greatest(inf-pago,0)) filter(where pago>0) c2_pos_valor, sum(inf-pago) filter(where pago>0) c2_liq_valor,
     sum(inf) filter(where g>0 and coalesce(einf,0)<1000000) s1_c1_com_valor, sum(inf) filter(where g=0 and coalesce(einf,0)<1000000) s1_c1_sem_valor,
     sum(greatest(inf-pago,0)) filter(where pago>0 and coalesce(einf,0)<1000000) s1_c2_pos_valor, sum(inf-pago) filter(where pago>0 and coalesce(einf,0)<1000000) s1_c2_liq_valor
     from itx where {fl}""")
out(f"""with b as ({' union all '.join(parts)}), tt as (select * from b where grupo='TOTAL da população')
 select b.*, b.c1_com_valor/tt.c1_com_valor pct_c1_com, b.c1_sem_valor/tt.c1_sem_valor pct_c1_sem,
  b.c2_pos_valor/tt.c2_pos_valor pct_c2_pos, b.c2_liq_valor/tt.c2_liq_valor pct_c2_liq,
  b.s1_c1_com_valor/tt.s1_c1_com_valor s1_pct_c1_com, b.s1_c1_sem_valor/tt.s1_c1_sem_valor s1_pct_c1_sem,
  b.s1_c2_pos_valor/tt.s1_c2_pos_valor s1_pct_c2_pos, b.s1_c2_liq_valor/tt.s1_c2_liq_valor s1_pct_c2_liq from b, tt""", 'C_03_tratamento_peso.csv')

# efeito na curva: classes principal x sem_tratamento já em C_01; aqui comparativo + top 10 que entram/saem
parts = []; parts2 = []
for cur, cen in [(k, e) for e in ('sem_tratamento', 'sem_trat_sem63') for k in ('c1_com', 'c1_sem', 'c2_pos')]:
    a, b = f"cv_{cur}__principal", f"cv_{cur}__{cen}"
    parts.append(f"""select '{cur}' curva, '{cen}' cenario_comparado,
      (select count(*) from {a}) chaves_principal, (select count(*) from {b}) chaves_sem_trat,
      (select count(*) from {a} where classe='A') A_principal, (select count(*) from {b} where classe='A') A_sem_trat,
      (select count(*) from {a} where classe='B') B_principal, (select count(*) from {b} where classe='B') B_sem_trat,
      (select count(*) from {a} where classe='C') C_principal, (select count(*) from {b} where classe='C') C_sem_trat,
      (select max(tot_pos) from {a}) valor_principal, (select max(tot_pos) from {b}) valor_sem_trat,
      (select count(*) from {a} x join {b} y using (tab,cod) where x.classe='A' and y.classe='A') A_comuns,
      (select count(*) from {a} x join {b} y using (tab,cod) where x.posto<=10 and y.posto<=10) top10_comuns,
      (select count(*) from {a} x join {b} y using (tab,cod) where x.posto<=50 and y.posto<=50) top50_comuns""")
    parts2.append(f"""select '{cur}' curva, '{cen}' cenario_comparado, coalesce(x.tab,y.tab) tabela, coalesce(x.cod,y.cod) codigo,
      x.posto posto_principal, y.posto posto_sem_trat, x.v valor_principal, y.v valor_sem_trat,
      case when x.posto<=10 and y.posto<=10 then 'permanece no top10' when x.posto<=10 then 'SAI do top10' else 'ENTRA no top10' end status
      from (select * from {a} where posto<=10) x full join (select * from {b} where posto<=10) y using (tab,cod)""")
out(" union all ".join(parts), 'C_04_tratamento_efeito.csv')
out("select * from (" + " union all ".join(parts2) + ") order by cenario_comparado, curva, coalesce(posto_principal,99), posto_sem_trat", 'C_04b_top10_entram_saem.csv')

# ---------- 5. comparação entre critérios ----------
PAIRS = [('c1_com', 'c2_pos'), ('c1_com', 'c1_sem'), ('c1_sem', 'c2_pos')]
parts = []; sp = []
for p, q in PAIRS:
    a, b = f"cv_{p}__principal", f"cv_{q}__principal"
    parts.append(f"""select '{p}' curva_1, '{q}' curva_2,
      (select count(*) from {a} where classe='A') n_A_1, (select count(*) from {b} where classe='A') n_A_2,
      (select count(*) from {a} x join {b} y using (tab,cod) where x.classe='A' and y.classe='A') n_A_comuns,
      (select sum(x.v) from {a} x join {b} y using (tab,cod) where x.classe='A' and y.classe='A')/(select sum(v) from {a} where classe='A') pct_valor_A1_coberto,
      (select sum(y.v) from {a} x join {b} y using (tab,cod) where x.classe='A' and y.classe='A')/(select sum(v) from {b} where classe='A') pct_valor_A2_coberto,
      (select sum(x.v) from {a} x join {b} y using (tab,cod) where x.classe='A' and y.classe='A')/(select max(tot_pos) from {a}) pct_valor_total_1_nos_A_comuns,
      (select sum(y.v) from {a} x join {b} y using (tab,cod) where x.classe='A' and y.classe='A')/(select max(tot_pos) from {b}) pct_valor_total_2_nos_A_comuns""")
    df = c.sql(f"select x.tab, x.cod, x.v v1, y.v v2, x.posto p1, y.posto p2 from {a} x join {b} y using (tab,cod) where x.v>0 and y.v>0").df()
    r_loc = df[['v1', 'v2']].rank(ascending=False, method='average')
    sp.append(dict(curva_1=p, curva_2=q, n_chaves_comuns_valor_positivo=len(df),
                   spearman_postos_nas_chaves_comuns=r_loc['v1'].corr(r_loc['v2'])))
out(" union all ".join(parts), 'C_05a_sobreposicao_A.csv')
pd.DataFrame(sp).to_csv(T + 'C_05b_spearman.csv', index=False)
c.sql("""create or replace table cx as select coalesce(x.tab,y.tab) tab, coalesce(x.cod,y.cod) cod,
  x.v v1, coalesce(x.classe,'ausente') k1, x.posto p1, y.v v2, coalesce(y.classe,'ausente') k2, y.posto p2
  from cv_c1_com__principal x full join cv_c2_pos__principal y using (tab,cod)""")
out("select k1 classe_c1_com, k2 classe_c2_pos, count(*) n_chaves, sum(v1) valor_c1_com, sum(v2) valor_c2_pos from cx group by all order by 1,2", 'C_05c_cruzamento_classes.csv')
out("""select * from (
 select 'A no critério 1 (com glosa) e C/ausente no 2' direcao, tab tabela, cod codigo, v1 valor_c1_com, k1 classe_c1, p1 posto_c1, v2 valor_c2_pos, k2 classe_c2, p2 posto_c2,
   row_number() over (order by v1 desc) r from cx where k1='A' and k2 in ('C','ausente')
 union all
 select 'A no critério 2 e C/ausente no 1 (com glosa)', tab, cod, v1, k1, p1, v2, k2, p2, row_number() over (order by v2 desc) from cx where k2='A' and k1 in ('C','ausente')
) where r<=30 order by direcao, r""", 'C_05d_A_versus_C.csv')

# ---------- 6. por tabela de referência ----------
RT = "case tab when '18' then 'diárias, taxas e gases (TUSS 18)' when '19' then 'materiais e OPME (TUSS 19)' when '20' then 'medicamentos (TUSS 20)' when '22' then 'procedimentos e eventos (TUSS 22)' when '63' then 'grupos de procedimentos e itens assistenciais (tabela 63; rótulos dos códigos em dicionario/grupos_tuss63.csv)' when '90' then 'pacote de operadora (90)' when '98' then 'pacote de operadora (98)' when '00' then 'tabela própria/sem tabela (00; IND_TABELA_PROPRIA=1 em 100% dos itens)' else 'outra' end"
out(f"""with b as (select tab, count(*) itens, count(distinct (tab,cod)) chaves,
  sum(inf) filter(where g>0) c1_com, sum(inf) filter(where g=0) c1_sem,
  sum(greatest(inf-pago,0)) filter(where pago>0) c2_pos, sum(inf-pago) filter(where pago>0) c2_liq,
  sum(inf) filter(where g>0 and coalesce(einf,0)<1000000) s1_c1_com, sum(inf) filter(where g=0 and coalesce(einf,0)<1000000) s1_c1_sem,
  sum(greatest(inf-pago,0)) filter(where pago>0 and coalesce(einf,0)<1000000) s1_c2_pos, sum(inf-pago) filter(where pago>0 and coalesce(einf,0)<1000000) s1_c2_liq from itx group by tab),
 tt as (select sum(c1_com) a, sum(c1_sem) b, sum(c2_pos) c, sum(c2_liq) d, sum(itens) n, sum(s1_c1_com) sa, sum(s1_c1_sem) sb, sum(s1_c2_pos) sc, sum(s1_c2_liq) sd from b),
 ca as (select tab, count(*) nA from cv_c1_com__principal where classe='A' group by tab),
 cb as (select tab, count(*) nA from cv_c2_pos__principal where classe='A' group by tab)
 select b.tab tabela, {RT} descricao, itens, itens/tt.n pct_itens, chaves, c1_com, c1_com/tt.a pct_c1_com, c1_sem, c1_sem/tt.b pct_c1_sem,
  c2_pos, c2_pos/tt.c pct_c2_pos, c2_liq, c2_liq/tt.d pct_c2_liq, coalesce(ca.nA,0) chaves_A_c1_com, coalesce(cb.nA,0) chaves_A_c2_pos,
  s1_c1_com, s1_c1_com/tt.sa s1_pct_c1_com, s1_c1_sem, s1_c1_sem/tt.sb s1_pct_c1_sem, s1_c2_pos, s1_c2_pos/tt.sc s1_pct_c2_pos, s1_c2_liq, s1_c2_liq/tt.sd s1_pct_c2_liq
 from b cross join tt left join ca using (tab) left join cb using (tab) order by tabela""", 'C_06_por_tabela.csv')

# ---------- 7. S1 ----------
parts = []; parts2 = []
for cur in ('c1_com', 'c1_sem', 'c2_pos'):
    a, b = f"cv_{cur}__principal", f"cv_{cur}__S1"
    parts.append(f"""select '{cur}' curva,
      (select count(*) from {a}) chaves_principal, (select count(*) from {b}) chaves_S1,
      (select count(*) from {a} where classe='A') A_principal, (select count(*) from {b} where classe='A') A_S1,
      (select count(*) from {a} where classe='B') B_principal, (select count(*) from {b} where classe='B') B_S1,
      (select count(*) from {a} where classe='C') C_principal, (select count(*) from {b} where classe='C') C_S1,
      (select max(tot_pos) from {a}) valor_principal, (select max(tot_pos) from {b}) valor_S1,
      (select count(*) from {a} x join {b} y using (tab,cod) where x.classe='A' and y.classe='A') A_comuns,
      (select count(*) from {a} x join {b} y using (tab,cod) where x.posto<=10 and y.posto<=10) top10_comuns,
      (select count(*) from {a} x join {b} y using (tab,cod) where x.posto<=10 and y.posto<=10 and x.posto=y.posto) top10_mesma_posicao""")
    parts2.append(f"""select '{cur}' curva, coalesce(x.tab,y.tab) tabela, coalesce(x.cod,y.cod) codigo,
      x.posto posto_principal, y.posto posto_S1, x.v valor_principal, y.v valor_S1, x.pct pct_principal, y.pct pct_S1,
      case when x.posto<=10 and y.posto<=10 then 'permanece no top10' when x.posto<=10 then 'SAI do top10' else 'ENTRA no top10' end status
      from (select * from {a} where posto<=10) x full join (select * from {b} where posto<=10) y using (tab,cod)""")
out(" union all ".join(parts), 'C_07a_S1_resumo.csv')
out("select * from (" + " union all ".join(parts2) + ") order by curva, coalesce(posto_principal,99), posto_S1", 'C_07b_S1_top10.csv')
out("""select tab tabela, count(distinct id) eventos_excluidos_S1, count(*) itens, sum(inf) valor_informado_itens,
  sum(inf) filter(where g>0) c1_com, sum(greatest(inf-pago,0)) filter(where pago>0) c2_pos
  from itx where coalesce(einf,0)>=1000000 group by tab order by tab""", 'C_07c_S1_excluidos_por_tabela.csv')

c.close()
shutil.rmtree(TMP, ignore_errors=True)
print('ok')
