# Perfil dos 564 eventos (principal, informado >= 1 mi, glosa >= 99% do informado)
import os
import duckdb
P = os.environ.get('GLOSA_PARQUET_DIR', os.path.join(os.environ.get('GLOSA_DATA_DIR', 'data'), 'parquet'))
F = os.path.join(os.environ.get('GLOSA_DATA_DIR', 'data'), 'derived', 'flags_evento.parquet')
c = duckdb.connect(); c.execute("SET memory_limit='6GB'; SET threads=6")
c.execute(f"CREATE VIEW cons_pq AS SELECT * FROM '{P}/cons.parquet'"); c.execute(f"CREATE VIEW det_pq AS SELECT * FROM '{P}/det.parquet'")
c.execute(f"CREATE VIEW flags_pq AS SELECT * FROM '{F}'")
c.execute("""CREATE TEMP VIEW e AS SELECT c.* FROM cons_pq c JOIN flags_pq f USING (ID_EVENTO_ATENCAO_SAUDE)
WHERE NOT f.evento_escala AND c.VL_EVENTO_INFORMADO>=1e6 AND c.VL_EVENTO_GLOSA>=0.99*c.VL_EVENTO_INFORMADO""")
print(c.execute("""SELECT NM_MODALIDADE, PORTE, (ANO_MES_EVENTO>='2025-07') sem2, count(*) n, round(sum(VL_EVENTO_GLOSA)/1e9,2) glosa_bi
FROM e GROUP BY ALL ORDER BY glosa_bi DESC""").df().to_string())
print(c.execute("""SELECT ANO_MES_EVENTO, count(*) n, round(sum(VL_EVENTO_GLOSA)/1e9,2) glosa_bi FROM e GROUP BY 1 ORDER BY 1""").df().to_string())
print(c.execute("""SELECT avg((ID_EVENTO_ATENCAO_SAUDE//100000 = 74139)::int) prop_bloco_74139, avg((VL_EVENTO_INFORMADO % 1 = 0)::int) prop_inf_inteiro,
 avg((VL_EVENTO_PAGO>0)::int) prop_pago_pos FROM e""").df().to_string())
