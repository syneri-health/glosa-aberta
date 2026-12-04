# Peso da tabela 98 e da tabela 63 por grupo (com/sem glosa), principal x S1, critério 1 (informado do item).
import os
import duckdb
P = os.environ.get('GLOSA_PARQUET_DIR', os.path.join(os.environ.get('GLOSA_DATA_DIR', 'data'), 'parquet'))
F = os.path.join(os.environ.get('GLOSA_DATA_DIR', 'data'), 'derived', 'flags_evento.parquet')
c = duckdb.connect(); c.execute("SET memory_limit='6GB'; SET threads=6")
c.execute(f"CREATE VIEW cons_pq AS SELECT * FROM '{P}/cons.parquet'"); c.execute(f"CREATE VIEW det_pq AS SELECT * FROM '{P}/det.parquet'")
c.execute(f"CREATE VIEW flags_pq AS SELECT * FROM '{F}'")
print(c.execute("""
WITH p AS (SELECT c.ID_EVENTO_ATENCAO_SAUDE, c.VL_EVENTO_GLOSA>0 com_glosa, c.VL_EVENTO_INFORMADO>=1e6 grande
  FROM cons_pq c JOIN flags_pq f USING (ID_EVENTO_ATENCAO_SAUDE) WHERE NOT f.evento_escala),
i AS (SELECT p.com_glosa, p.grande, d.CD_TABELA_REFERENCIA tab, d.VL_ITEM_EVENTO_INFORMADO v
  FROM det_pq d JOIN p USING (ID_EVENTO_ATENCAO_SAUDE) WHERE d.VL_ITEM_EVENTO_INFORMADO IS NOT NULL)
SELECT com_glosa, pop,
 round(sum(v)/1e9,2) total_bi,
 round(sum(v) FILTER (WHERE tab='98')/sum(v),3) pct_t98,
 round(sum(v) FILTER (WHERE tab='63')/sum(v),3) pct_t63
FROM (SELECT *, 'principal' pop FROM i UNION ALL SELECT *, 's1' FROM i WHERE NOT grande)
GROUP BY ALL ORDER BY 1,2""").df().to_string())

# Taxa do principal retirando só os eventos >= 1 mi com glosa >= 99% do informado
print(c.execute("""
WITH p AS (SELECT c.* FROM cons_pq c JOIN flags_pq f USING (ID_EVENTO_ATENCAO_SAUDE) WHERE NOT f.evento_escala)
SELECT count(*) FILTER (WHERE VL_EVENTO_INFORMADO>=1e6 AND VL_EVENTO_GLOSA>=0.99*VL_EVENTO_INFORMADO) n_564,
 sum(VL_EVENTO_GLOSA) FILTER (WHERE VL_EVENTO_INFORMADO>=1e6 AND VL_EVENTO_GLOSA>=0.99*VL_EVENTO_INFORMADO)/sum(VL_EVENTO_GLOSA) prop_glosa_principal,
 sum(VL_EVENTO_GLOSA) FILTER (WHERE NOT (VL_EVENTO_INFORMADO>=1e6 AND VL_EVENTO_GLOSA>=0.99*VL_EVENTO_INFORMADO))
 / sum(VL_EVENTO_INFORMADO) FILTER (WHERE NOT (VL_EVENTO_INFORMADO>=1e6 AND VL_EVENTO_GLOSA>=0.99*VL_EVENTO_INFORMADO)) tv_sem_564
FROM p""").df().to_string())
