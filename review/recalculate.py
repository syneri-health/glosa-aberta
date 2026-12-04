# Recálculo dos números principais, escrito à parte e sem reaproveitar o código de analysis/.
# Parte só das definições em palavras (docs/metodo.md) e dos parquets convertidos.
# Uso: python review/recalculate.py   (lê $GLOSA_PARQUET_DIR ou $GLOSA_DATA_DIR/parquet)
import duckdb, csv, os, shutil
_REPO=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_DATA=os.path.abspath(os.environ.get('GLOSA_DATA_DIR', os.path.join(_REPO,'data')))
P=os.path.abspath(os.environ.get('GLOSA_PARQUET_DIR', os.path.join(_DATA,'parquet')))
OUT=os.environ.get('GLOSA_RECALC_OUT', os.path.join(_REPO,'review','recalculated_numbers.csv'))
T=os.path.join(_DATA,'_tmp','recalc')
MEM=os.environ.get('GLOSA_DUCKDB_MEMORY','8GB'); THR=os.environ.get('GLOSA_DUCKDB_THREADS','8')
os.makedirs(T,exist_ok=True)
c=duckdb.connect()
c.sql(f"SET memory_limit='{MEM}'; SET threads={THR}; SET temp_directory='{T}'")
c.sql(f"CREATE VIEW cons AS SELECT * FROM '{P}/cons.parquet'")
c.sql(f"CREATE VIEW det AS SELECT * FROM '{P}/det.parquet'")
out=[]
def put(n,item,v): out.append((n,item,v)); print(n,item,v)
def one(q): return c.sql(q).fetchone()

# R2: eventos com ao menos 1 item em escala x1000
c.sql("""CREATE TEMP TABLE r2 AS SELECT DISTINCT ID_EVENTO_ATENCAO_SAUDE id FROM det
 WHERE VL_ITEM_EVENTO_PAGO>0 AND VL_ITEM_EVENTO_INFORMADO/VL_ITEM_EVENTO_PAGO BETWEEN 999 AND 1001""")
c.sql("""CREATE TEMP TABLE ev AS SELECT ID_EVENTO_ATENCAO_SAUDE id, ANO_MES_EVENTO am, UF_PRESTADOR uf,
 VL_EVENTO_INFORMADO inf, VL_EVENTO_PAGO pag, VL_EVENTO_GLOSA gl, LG_VALOR_PREESTABELECIDO pre,
 (ID_EVENTO_ATENCAO_SAUDE IN (SELECT id FROM r2)) is_r2 FROM cons""")
c.sql("CREATE TEMP VIEW pri AS SELECT * FROM ev WHERE NOT is_r2")
c.sql("CREATE TEMP VIEW s1 AS SELECT * FROM pri WHERE inf < 1000000.00")

# 1
r=one("SELECT count(*),sum(inf),sum(pag),sum(gl) FROM ev")
for k,v in zip(['eventos','soma_informado','soma_pago','soma_glosa'],r): put(1,k,v)
# 2
r=one("SELECT count(*),sum(inf),sum(gl) FROM ev WHERE is_r2")
for k,v in zip(['eventos','soma_informado','soma_glosa'],r): put(2,k,v)
put(2,'ids_r2_distintos',one("SELECT count(*) FROM r2")[0])
# 3,4
for n,vw in [(3,'pri'),(4,'s1')]:
    r=one(f"SELECT count(*),sum(gl)/sum(inf),avg((gl>0)::INT) FROM {vw}")
    put(n,'eventos',r[0]); put(n,'taxa_valor',round(float(r[1]),6)); put(n,'taxa_numero',round(float(r[2]),6))
# 5,6
for n,cond in [(5,'gl=0'),(6,'gl>0')]:
    r=one(f"SELECT count(*),avg(inf),median(inf),avg(pag),median(pag) FROM pri WHERE {cond} AND pag>0")
    for k,v in zip(['eventos','media_informado','mediana_informado','media_pago','mediana_pago'],r): put(n,k,round(float(v),2) if k!='eventos' else v)
# 7
for lab,vw in [('principal','pri'),('S1','s1')]:
    for sem,a,b in [('2025S1','2025-01','2025-06'),('2025S2','2025-07','2025-12')]:
        r=one(f"""SELECT count(*),sum(gl)/sum(inf) FROM {vw} WHERE pre=0 AND pag+gl>=inf-1 AND am BETWEEN '{a}' AND '{b}'""")
        put(7,f'painel_{lab}_{sem}_eventos',r[0]); put(7,f'painel_{lab}_{sem}_taxa_valor',round(float(r[1]),6))
# 8
put(8,'p99_9_informado',round(float(one("SELECT quantile_cont(inf,0.999) FROM pri WHERE inf>0")[0]),2))

# 9,10 curva ABC
def abc(n,base_sql,label):
    c.sql(f"CREATE OR REPLACE TEMP TABLE k AS {base_sql}")
    c.sql("""CREATE OR REPLACE TEMP TABLE kr AS SELECT *, sum(v) OVER (ORDER BY v DESC, tab, proc ROWS UNBOUNDED PRECEDING)/sum(v) OVER () cum,
             v/sum(v) OVER () pct, row_number() OVER (ORDER BY v DESC, tab, proc) rk FROM k""")
    tot,nk=one("SELECT sum(v),count(*) FROM k")
    put(n,f'{label}_soma_total',tot); put(n,f'{label}_n_chaves',nk)
    a=one("SELECT count(*) FROM kr WHERE cum<=0.8")[0]
    put(n,'classeA_cum_le_80',a); put(n,'classeA_incluindo_chave_que_cruza_80',a+1)
    for rk,tab,proc,v,p in c.sql("SELECT rk,tab,proc,v,pct FROM kr WHERE rk<=3 ORDER BY rk").fetchall():
        put(n,f'top{rk}',f'{tab}|{proc}|{v}|{round(float(p)*100,4)}%')
abc(9,"""SELECT CD_TABELA_REFERENCIA tab, CD_PROCEDIMENTO proc, sum(VL_ITEM_EVENTO_INFORMADO) v FROM det
 WHERE VL_ITEM_EVENTO_INFORMADO IS NOT NULL AND ID_EVENTO_ATENCAO_SAUDE IN (SELECT id FROM pri WHERE gl>0) GROUP BY 1,2""",'crit1_inf')
put(10,'soma_liquida_d',one("""SELECT sum(VL_ITEM_EVENTO_INFORMADO-VL_ITEM_EVENTO_PAGO) FROM det WHERE VL_ITEM_EVENTO_INFORMADO IS NOT NULL
 AND VL_ITEM_EVENTO_PAGO>0 AND ID_EVENTO_ATENCAO_SAUDE IN (SELECT id FROM pri)""")[0])
abc(10,"""SELECT CD_TABELA_REFERENCIA tab, CD_PROCEDIMENTO proc, sum(greatest(VL_ITEM_EVENTO_INFORMADO-VL_ITEM_EVENTO_PAGO,0)) v FROM det
 WHERE VL_ITEM_EVENTO_INFORMADO IS NOT NULL AND VL_ITEM_EVENTO_PAGO>0 AND ID_EVENTO_ATENCAO_SAUDE IN (SELECT id FROM pri) GROUP BY 1,2""",'crit2_dpos')

# Checagens
r=one("SELECT count(*),count(DISTINCT ID_EVENTO_ATENCAO_SAUDE),count(*) FILTER (WHERE ID_EVENTO_ATENCAO_SAUDE IS NULL) FROM cons")
put('C1','cons_linhas',r[0]); put('C1','cons_ids_distintos',r[1]); put('C1','cons_ids_nulos',r[2])
r=one("""WITH d AS (SELECT ID_EVENTO_ATENCAO_SAUDE id, sum(VL_ITEM_EVENTO_INFORMADO) si, sum(VL_ITEM_EVENTO_PAGO) sp FROM det GROUP BY 1)
 SELECT count(*), count(*) FILTER (WHERE d.id IS NULL),
  count(*) FILTER (WHERE abs(coalesce(d.si,0)-coalesce(e.inf,0))<=1),
  count(*) FILTER (WHERE abs(coalesce(d.sp,0)-coalesce(e.pag,0))<=1),
  (SELECT count(*) FROM d WHERE id NOT IN (SELECT id FROM ev)) FROM ev e LEFT JOIN d ON d.id=e.id""")
for k,v in zip(['eventos','cons_sem_det','inf_det_eq_cons_tol1','pago_det_eq_cons_tol1','ids_det_sem_cons'],r): put('C2',k,v)
r=one("""SELECT (SELECT sum(inf) FROM ev)-(SELECT sum(s) FROM (SELECT sum(inf) s FROM ev GROUP BY uf)),
 (SELECT count(*) FROM ev WHERE uf IS NULL), (SELECT count(DISTINCT uf) FROM ev),
 (SELECT count(*) FROM ev WHERE abs(inf-pag-gl)>1), (SELECT count(*) FROM ev WHERE inf IS NULL OR pag IS NULL OR gl IS NULL),
 (SELECT count(*) FROM ev WHERE gl<0)""")
for k,v in zip(['dif_soma_inf_total_vs_por_uf','uf_nula','n_uf','eventos_inf_ne_pago_mais_glosa_tol1','eventos_valor_nulo','eventos_glosa_negativa'],r): put('C3',k,v)

# Adendo 11: faixa de limiares (exclui informado >= limiar)
for L in [250000,500000,1000000,2000000,5000000,10000000]:
    r=one(f"SELECT count(*) FILTER (WHERE inf>={L}), count(*) FILTER (WHERE inf<{L}), sum(gl) FILTER (WHERE inf<{L})/sum(inf) FILTER (WHERE inf<{L}), avg((gl>0)::INT) FILTER (WHERE inf<{L}) FROM pri")
    put(11,f'lim{L}_excluidos',r[0]); put(11,f'lim{L}_eventos_restantes',r[1])
    put(11,f'lim{L}_taxa_valor',round(float(r[2]),6)); put(11,f'lim{L}_taxa_numero',round(float(r[3]),6))
# Adendo 12: eventos >= 1 mi com glosa >= 99% do informado
r=one("""SELECT count(*), sum(gl), sum(gl)/(SELECT sum(gl) FROM pri),
 avg((am>='2025-07')::INT), avg((left(CAST(id AS VARCHAR),5)='74139')::INT)
 FROM pri WHERE inf>=1000000 AND gl>=0.99*inf""")
for k,v in zip(['eventos','soma_glosa','pct_glosa_principal','pct_2o_semestre','pct_id_prefixo_74139'],r):
    put(12,k,round(float(v),6) if k.startswith('pct') else v)

with open(OUT,'w',newline='') as f:
    w=csv.writer(f); w.writerow(['numero','item','valor']); w.writerows(out)
c.close(); shutil.rmtree(T,ignore_errors=True)
