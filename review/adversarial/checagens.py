# Leitura adversarial: checagens feitas para tentar derrubar o relatório (só leitura dos parquets).
import os
import duckdb
P = os.environ.get('GLOSA_PARQUET_DIR', os.path.join(os.environ.get('GLOSA_DATA_DIR', 'data'), 'parquet'))
F = os.path.join(os.environ.get('GLOSA_DATA_DIR', 'data'), 'derived', 'flags_evento.parquet')
c = duckdb.connect(); c.execute("SET memory_limit='6GB'; SET threads=6")
c.execute(f"CREATE VIEW cons_pq AS SELECT * FROM '{P}/cons.parquet'"); c.execute(f"CREATE VIEW det_pq AS SELECT * FROM '{P}/det.parquet'")
c.execute(f"CREATE VIEW flags_pq AS SELECT * FROM '{F}'")
c.execute("""CREATE TEMP VIEW ev AS
SELECT c.*, f.evento_escala, f.todos_mult10, f.fechado
FROM cons_pq c JOIN flags_pq f USING (ID_EVENTO_ATENCAO_SAUDE)""")
c.execute("CREATE TEMP VIEW p AS SELECT * FROM ev WHERE NOT evento_escala")
def q(t, s):
    print('\n##', t); print(c.execute(s).df().to_string())
q('totais principal / S1 (recontagem)', """
SELECT count(*) n, sum(VL_EVENTO_GLOSA)/sum(VL_EVENTO_INFORMADO) tv, avg((VL_EVENTO_GLOSA>0)::int) tn,
 count(*) FILTER (WHERE VL_EVENTO_INFORMADO<1e6) n_s1,
 sum(VL_EVENTO_GLOSA) FILTER (WHERE VL_EVENTO_INFORMADO<1e6)/sum(VL_EVENTO_INFORMADO) FILTER (WHERE VL_EVENTO_INFORMADO<1e6) tv_s1
FROM p""")
q('limiar de S1 alternativo', """
SELECT lim, count(*) FILTER (WHERE VL_EVENTO_INFORMADO>=lim) n_fora,
 sum(VL_EVENTO_GLOSA) FILTER (WHERE VL_EVENTO_INFORMADO<lim)/sum(VL_EVENTO_INFORMADO) FILTER (WHERE VL_EVENTO_INFORMADO<lim) tv
FROM p, (VALUES (250000),(500000),(1000000),(2000000),(5000000)) t(lim) GROUP BY lim ORDER BY lim""")
q('todos_mult10 (informado múltiplo de 10 em todos os itens) dentro de S1', """
SELECT todos_mult10, count(*) n, sum(VL_EVENTO_INFORMADO) inf, sum(VL_EVENTO_PAGO) pago, sum(VL_EVENTO_GLOSA) glosa,
 sum(VL_EVENTO_GLOSA)/sum(VL_EVENTO_INFORMADO) tv, avg((VL_EVENTO_GLOSA>0)::int) tn
FROM p WHERE VL_EVENTO_INFORMADO<1e6 GROUP BY 1""")
q('S1 sem todos_mult10', """
SELECT sum(VL_EVENTO_GLOSA)/sum(VL_EVENTO_INFORMADO) tv FROM p WHERE VL_EVENTO_INFORMADO<1e6 AND NOT todos_mult10""")
q('eventos >= 1 mi no principal: por semestre, modalidade, porte', """
SELECT (ANO_MES_EVENTO>='2025-07') sem2, NM_MODALIDADE, PORTE, count(*) n,
 round(sum(VL_EVENTO_INFORMADO)/1e9,2) inf_bi, round(sum(VL_EVENTO_GLOSA)/1e9,2) glosa_bi, round(sum(VL_EVENTO_PAGO)/1e9,3) pago_bi
FROM p WHERE VL_EVENTO_INFORMADO>=1e6 GROUP BY ALL ORDER BY inf_bi DESC LIMIT 12""")
q('eventos >= 1 mi: glosa >= 99% do informado', """
SELECT (VL_EVENTO_GLOSA>=0.99*VL_EVENTO_INFORMADO) glosa99, count(*) n, round(sum(VL_EVENTO_GLOSA)/1e9,2) glosa_bi, round(sum(VL_EVENTO_INFORMADO)/1e9,2) inf_bi
FROM p WHERE VL_EVENTO_INFORMADO>=1e6 GROUP BY 1""")
q('eventos >= 1 mi: por mês', """
SELECT ANO_MES_EVENTO, count(*) n, round(sum(VL_EVENTO_INFORMADO)/1e9,2) inf_bi FROM p WHERE VL_EVENTO_INFORMADO>=1e6 GROUP BY 1 ORDER BY 1""")
q('RR: efeito dos maiores eventos', """
SELECT count(*) n_ge1mi, sum(VL_EVENTO_INFORMADO) inf_ge1mi, sum(VL_EVENTO_GLOSA) gl_ge1mi, max(VL_EVENTO_INFORMADO) max_inf
FROM p WHERE UF_PRESTADOR='RR' AND VL_EVENTO_INFORMADO>=1e6""")
q('UFs onde S1 > principal', """
SELECT UF_PRESTADOR, sum(VL_EVENTO_GLOSA)/sum(VL_EVENTO_INFORMADO) tv_p,
 sum(VL_EVENTO_GLOSA) FILTER (WHERE VL_EVENTO_INFORMADO<1e6)/sum(VL_EVENTO_INFORMADO) FILTER (WHERE VL_EVENTO_INFORMADO<1e6) tv_s1
FROM p GROUP BY 1 HAVING tv_s1>tv_p ORDER BY 1""")
q('H recálculo: caráter de atendimento', """
SELECT coalesce(CD_CARATER_ATENDIMENTO,'nulo') car, count(*) n, sum(VL_EVENTO_GLOSA)/sum(VL_EVENTO_INFORMADO) tv,
 avg((VL_EVENTO_GLOSA>0)::int) tn,
 sum(VL_EVENTO_GLOSA) FILTER (WHERE VL_EVENTO_INFORMADO<1e6)/sum(VL_EVENTO_INFORMADO) FILTER (WHERE VL_EVENTO_INFORMADO<1e6) tv_s1
FROM p GROUP BY 1 ORDER BY 1""")
q('A recálculo: pago=0 e glosa=0 (principal e S1)', """
SELECT count(*) n, sum(VL_EVENTO_INFORMADO) inf, avg(VL_EVENTO_INFORMADO) media, sum(fechado::int) fechados,
 count(*) FILTER (WHERE VL_EVENTO_INFORMADO<1e6) n_s1, sum(VL_EVENTO_INFORMADO) FILTER (WHERE VL_EVENTO_INFORMADO<1e6) inf_s1,
 avg(VL_EVENTO_INFORMADO) FILTER (WHERE VL_EVENTO_INFORMADO<1e6) media_s1,
 sum(fechado::int) FILTER (WHERE VL_EVENTO_INFORMADO<=1) fech_inf_le1
FROM p WHERE VL_EVENTO_PAGO=0 AND VL_EVENTO_GLOSA=0""")
q('taxa em número por corte', """
SELECT 'bruto' corte, avg((VL_EVENTO_GLOSA>0)::int) tn FROM ev
UNION ALL SELECT 'principal', avg((VL_EVENTO_GLOSA>0)::int) FROM p
UNION ALL SELECT 'escopo_painel', avg((VL_EVENTO_GLOSA>0)::int) FROM p WHERE LG_VALOR_PREESTABELECIDO=0 AND fechado""")

# --- pacotes (tabela 98) do topo: concentração por UF e município do prestador (sem nomear município)
q('pacotes do topo: nº de UFs e de municípios prestadores distintos', """
WITH it AS (SELECT DISTINCT d.ID_EVENTO_ATENCAO_SAUDE, d.CD_PROCEDIMENTO FROM det_pq d
  WHERE d.CD_TABELA_REFERENCIA='98' AND d.CD_PROCEDIMENTO IN ('64618366','64150330','84561866','84451823','84431520'))
SELECT it.CD_PROCEDIMENTO, count(*) n_ev, count(DISTINCT p.UF_PRESTADOR) n_uf, count(DISTINCT p.CD_MUNICIPIO_PRESTADOR) n_mun,
 count(DISTINCT p.NM_MODALIDADE) n_mod, count(DISTINCT p.PORTE) n_porte,
 max(cnt_uf) FILTER (WHERE true) dummy
FROM it JOIN p USING (ID_EVENTO_ATENCAO_SAUDE),
 (SELECT 1 cnt_uf) GROUP BY 1 ORDER BY 2 DESC""")
q('pacotes do topo: participação do maior município no nº de eventos do código', """
WITH it AS (SELECT DISTINCT d.ID_EVENTO_ATENCAO_SAUDE, d.CD_PROCEDIMENTO FROM det_pq d
  WHERE d.CD_TABELA_REFERENCIA='98' AND d.CD_PROCEDIMENTO IN ('64618366','64150330','84561866','84451823','84431520')),
m AS (SELECT it.CD_PROCEDIMENTO, p.CD_MUNICIPIO_PRESTADOR, count(*) n FROM it JOIN p USING (ID_EVENTO_ATENCAO_SAUDE) GROUP BY 1,2)
SELECT CD_PROCEDIMENTO, max(n)/sum(n) prop_maior_mun FROM m GROUP BY 1 ORDER BY 1""")
q('classe pública de G: quantos eventos >= 1 mi explicam a queda (via contagem principal - S1 da tabela)', "SELECT 22603-22596 AS eventos")
