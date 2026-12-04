"""Análise E — Coerência externa: PDA 057 (painel de glosas, ANS) × TISS hospitalar 2025.

Rodar: python analysis/13_E_pda057.py   (duckdb + pandas; grava results/tables/E_*.csv)

FONTES
  PDA 057: originais/painel_de_glosas-057/dados/pda-057-painel_de_glosas-percentual_glosa_{inicial,final}.csv (';', vírgula decimal, "-" = inconsistente → nulo).
    Filtro: CD_PERIODO in ('2025-01','2025-02') (semestres: 2025-01 = jan–jun, 2025-02 = jul–dez) e NM_SEGMENTACAO_OPERADORA = 'Operadora Médico-Hospitalar'.
    A coluna da glosa inicial se chama PC_GLOSA_INCIAL no arquivo (grafia original). Unidade: operadora × semestre (percentual, sem numerador/denominador).
  TISS: cons.parquet + flags_evento.parquet. Unidade: evento de internação. Semestre 1 = ANO_MES_EVENTO <= 2025-06.
POPULAÇÕES TISS (taxa ponderada em valor = Σ VL_EVENTO_GLOSA / Σ VL_EVENTO_INFORMADO; taxa em número = eventos com glosa>0 / eventos)
  escopo_painel = sem R2 + LG_VALOR_PREESTABELECIDO=0 + evento fechado (pago + glosa >= informado − 1)  [Emenda 1]
  escopo_painel_s1 = escopo_painel e informado < R$ 1 mi (Emenda 1, S1)
  principal     = sem R2
  s1            = sem R2 e informado < R$ 1 mi
  principal_preest0 = sem R2 e LG_VALOR_PREESTABELECIDO=0 (sem exigir fechado; para ver o efeito do filtro "fechado")
MAPEAMENTO (explícito, ver E_mapeamento_porte_modalidade.csv; chave de junção = coluna chave_tiss)
  Porte PDA 'Grande'→'GRANDE', 'Médio'→'MÉDIO', 'Pequeno'→'PEQUENO'; 'Não Informado' (PDA) NÃO tem equivalente confirmado no TISS
  ('SEM BENEFICIÁRIOS' é outra categoria; não mapeado, sem junção). Modalidade: nomes idênticos nas duas bases (comparação sem caixa).
ARQUIVOS
  E_mapeamento_porte_modalidade.csv   mapa PDA → TISS e se foi encontrado, com nº de operadoras (PDA) e de eventos (TISS).
  E_pda057_estatisticas.csv           por período × recorte (total, porte, modalidade, porte×modalidade): n_registros_operadora (linhas),
      n_validas e n_invalidas (por indicador), mediana, media_simples, p25, p75 do % de glosa inicial e final (em pontos percentuais, como publicado),
      min e max só no nível total.
  E_tiss_taxas.csv                    por semestre × recorte × população: n_eventos, n_com_glosa, soma_informado, soma_glosa, taxa_glosa_valor, taxa_glosa_numero (em fração 0–1).
  E_comparacao.csv                    junção por (semestre↔período, porte, modalidade): estatísticas PDA (em %) e taxas TISS (em %), e diferenças em pp:
      dif_escopo_painel_menos_mediana_inicial / _final, dif_escopo_painel_menos_media_inicial / _final (TISS ponderada − PDA entre operadoras).
  E_salto_2025_02_pda.csv             agregado: variação 2025-02 − 2025-01 (pp) de mediana e média simples de % glosa inicial e final por porte×modalidade,
      com n de operadoras nos dois períodos; sem listar operadora.
  E_tiss_r2_contexto.csv              por semestre × porte × modalidade: eventos e informado R2 (erro de escala) e proporção do bruto, taxa em valor bruta e principal.
  E_contagem_recortes.csv             contagem de recortes (período × porte/modalidade, de E_comparacao.csv; 'todos_os_recortes' e por tipo de recorte): para escopo_painel e
      escopo_painel_s1, n com valor nas duas bases (TISS e mediana inicial PDA), n com TISS > mediana inicial, n com TISS <= mediana inicial, e n de operadoras PDA
      (registros operadora×período) nos recortes com TISS <= mediana; para s1 vs painel, n em que |TISS − mediana| diminui com S1 (denominador = recortes com valor nas duas bases e nos dois escopos).
  E_diferencas_escopo.csv             diferenças de escopo entre PDA 057 e TISS aberto (texto, a partir da ficha técnica e do dicionário).
LIMITES: unidades diferentes (entre operadoras × ponderada por valor; guias de todos os tipos × só internação; TISS não identifica operadora).
Sem linguagem causal; não é estimativa nacional.
"""
import duckdb, pandas as pd
from _paths import TABLES, duck_settings, register_views, cleanup_tmp, ANS
T = f'{TABLES}/'
c = duckdb.connect()
register_views(c)
c.sql(duck_settings('7GB', 6, '_tmp_a'))
D = f'{ANS}/painel_de_glosas-057/dados/pda-057-painel_de_glosas-percentual_glosa_'
def rd(f, col):
    return f"""select REGISTRO_OPERADORA reg, CD_PERIODO periodo, DE_PORTE_OPERADORA porte_pda, NM_MODALIDADE_OPERADORA modalidade,
      try_cast(replace(nullif({col},'-'),',','.') as double) v from read_csv('{D}{f}.csv',delim=';',all_varchar=true)
      where CD_PERIODO in ('2025-01','2025-02') and NM_SEGMENTACAO_OPERADORA='Operadora Médico-Hospitalar'"""
c.sql(f"""create table pda as select i.reg, i.periodo, i.porte_pda, i.modalidade, i.v ini, f.v fin from ({rd('inicial','PC_GLOSA_INCIAL')}) i
  full join ({rd('final','PC_GLOSA_FINAL')}) f on i.reg=f.reg and i.periodo=f.periodo""")
print(c.sql("select count(*), count(ini), count(fin), count(distinct reg) from pda").fetchall())
# mapeamento
MP = {'Grande':'GRANDE','Médio':'MÉDIO','Pequeno':'PEQUENO'}
tiss_porte = [r[0] for r in c.sql("select distinct PORTE from cons_pq").fetchall()]
tiss_mod = {r[0].casefold(): r[0] for r in c.sql("select distinct NM_MODALIDADE from cons_pq").fetchall()}
pda_porte = [r[0] for r in c.sql("select distinct porte_pda from pda").fetchall()]
pda_mod = [r[0] for r in c.sql("select distinct modalidade from pda").fetchall()]
map_rows=[]
cnt_p = dict(c.sql("select porte_pda, count(distinct reg) from pda group by 1").fetchall())
cnt_m = dict(c.sql("select modalidade, count(distinct reg) from pda group by 1").fetchall())
ev_p = dict(c.sql("select PORTE, count(*) from cons_pq group by 1").fetchall())
ev_m = dict(c.sql("select NM_MODALIDADE, count(*) from cons_pq group by 1").fetchall())
for p in sorted(pda_porte):
    t = MP.get(p); map_rows.append(('porte',p,t,t in tiss_porte if t else False,cnt_p.get(p),ev_p.get(t) if t else None))
for p in sorted(tiss_porte):
    if p not in MP.values(): map_rows.append(('porte',None,p,False,None,ev_p.get(p)))
for m_ in sorted(pda_mod):
    t = tiss_mod.get(m_.casefold()); map_rows.append(('modalidade',m_,t,t is not None,cnt_m.get(m_),ev_m.get(t) if t else None))
for k,t in sorted(tiss_mod.items()):
    if t.casefold() not in [x.casefold() for x in pda_mod]: map_rows.append(('modalidade',None,t,False,None,ev_m.get(t)))
mp = pd.DataFrame(map_rows, columns=['dimensao','rotulo_pda','chave_tiss','encontrado_nas_duas_bases','n_operadoras_pda_2025','n_eventos_tiss_2025'])
mp.to_csv(T+'E_mapeamento_porte_modalidade.csv', index=False); print(mp.to_string())
mod_map = {m_: tiss_mod.get(m_.casefold()) for m_ in pda_mod}
pdf = c.sql("select * from pda").df()
pdf['porte']=pdf.porte_pda.map(lambda p: MP.get(p, 'NÃO INFORMADO (PDA; sem equivalente no TISS)'))
pdf['modalidade_t']=pdf.modalidade.map(mod_map)
c.register('pdf', pdf)
# Regra de publicação: recortes do PDA 057 com 1 ou 2 operadoras têm as estatísticas suprimidas nas tabelas gravadas
# (com uma operadora, a "mediana" é o valor dela). Os cálculos internos (E_contagem_recortes.csv) usam os valores completos.
MIN_OPERADORAS = 3
PDA_STATS = ['mediana_inicial','media_simples_inicial','p25_inicial','p75_inicial','min_inicial','max_inicial',
             'mediana_final','media_simples_final','p25_final','p75_final','min_final','max_final']
def suprime(df, grupos):
    """grupos: lista de (coluna_n, colunas_a_suprimir). Esvazia as colunas quando 0 < n < MIN_OPERADORAS."""
    df = df.copy(); flag = pd.Series(False, index=df.index)
    for ncol, cols in grupos:
        m = df[ncol].notna() & (df[ncol] > 0) & (df[ncol] < MIN_OPERADORAS)
        df.loc[m, [c for c in cols if c in df.columns]] = None
        flag |= m
    df['suprimido_n_menor_3'] = flag.astype(int)
    return df
# estatísticas PDA
def st(col):
    return f"""count(*) FILTER (WHERE {col} IS NOT NULL) n_validas_{col}, count(*) FILTER (WHERE {col} IS NULL) n_invalidas_{col},
 quantile_cont({col},0.5) mediana_{col}, avg({col}) media_simples_{col}, quantile_cont({col},0.25) p25_{col}, quantile_cont({col},0.75) p75_{col}"""
parts=[]
for rn,pk,mk in [('total',"'todos'","'todos'"),('porte','porte',"'todos'"),('modalidade',"'todos'",'modalidade_t'),('porte_x_modalidade','porte','modalidade_t')]:
    parts.append(f"""select periodo, '{rn}' recorte, {pk} porte, {mk} modalidade, count(*) n_registros_operadora, {st('ini')}, {st('fin')},
      {"min(ini) min_ini, max(ini) max_ini, min(fin) min_fin, max(fin) max_fin" if rn=='total' else "NULL::double min_ini, NULL::double max_ini, NULL::double min_fin, NULL::double max_fin"} from pdf group by all""")
est = c.sql(" union all ".join(parts)+" order by 1,2,3,4").df()
est = est.rename(columns=lambda x: x.replace('_ini','_inicial').replace('_fin','_final') if x[:3] in ('n_v','n_i','med','med','p25','p75','min','max') or x.startswith('media') else x)
suprime(est, [('n_registros_operadora', PDA_STATS)]).to_csv(T+'E_pda057_estatisticas.csv', index=False)
# salto
a = est[est.recorte.isin(['porte_x_modalidade','modalidade','total','porte'])]
s1_ = a[a.periodo=='2025-01'].drop(columns='periodo'); s2_ = a[a.periodo=='2025-02'].drop(columns='periodo')
key=['recorte','porte','modalidade']
cols=['n_registros_operadora','mediana_inicial','media_simples_inicial','mediana_final','media_simples_final']
sal = s1_[key+cols].merge(s2_[key+cols], on=key, how='outer', suffixes=('_2025_01','_2025_02'))
for k in ['mediana_inicial','media_simples_inicial','mediana_final','media_simples_final']:
    sal['delta_pp_'+k]=sal[k+'_2025_02']-sal[k+'_2025_01']
DELTAS = [c for c in sal.columns if c.startswith('delta_pp_')]
suprime(sal, [(f'n_registros_operadora_{p}', [f'{k}_{p}' for k in cols[1:]]+DELTAS) for p in ('2025_01','2025_02')]).sort_values(key).to_csv(T+'E_salto_2025_02_pda.csv', index=False)
# TISS
c.sql("""create table t as select c.PORTE porte, c.NM_MODALIDADE modalidade, (c.ANO_MES_EVENTO<='2025-06') s1,
 c.VL_EVENTO_INFORMADO inf, c.VL_EVENTO_GLOSA glosa, c.LG_VALOR_PREESTABELECIDO pre, coalesce(f.evento_escala,false) r2, f.fechado
 from cons_pq c join flags_pq f using (ID_EVENTO_ATENCAO_SAUDE)""")
POPS = [('escopo_painel','not r2 and pre=0 and fechado'),('escopo_painel_s1','not r2 and pre=0 and fechado and inf<1000000'),('principal','not r2'),('s1','not r2 and inf<1000000'),('principal_preest0','not r2 and pre=0')]
RECS = [('total',"'todos'","'todos'"),('porte','porte',"'todos'"),('modalidade',"'todos'",'modalidade'),('porte_x_modalidade','porte','modalidade')]
qs=[]
for pn,w in POPS:
    for rn,pk,mk in RECS:
        qs.append(f"""select case when s1 then '2025-01' else '2025-02' end periodo, '{rn}' recorte, {pk} porte, {mk} modalidade, '{pn}' populacao,
          count(*) n_eventos, count(*) filter(where glosa>0) n_com_glosa, sum(inf) soma_informado, sum(glosa) soma_glosa,
          sum(glosa)/nullif(sum(inf),0) taxa_glosa_valor, count(*) filter(where glosa>0)::double/count(*) taxa_glosa_numero from t where {w} group by all""")
tt = c.sql(" union all ".join(qs)+" order by 1,2,3,4,5").df()
tt.rename(columns={'periodo':'semestre_periodo_pda'}).to_csv(T+'E_tiss_taxas.csv', index=False)
# comparação
tw = tt.pivot_table(index=['periodo','recorte','porte','modalidade'], columns='populacao', values=['taxa_glosa_valor','taxa_glosa_numero','n_eventos'], aggfunc='first')
tw.columns=[f'tiss_{a}_{b}' for a,b in tw.columns]; tw=tw.reset_index()
for col in [x for x in tw.columns if 'taxa' in x]: tw[col]=tw[col]*100
pe = est.copy()
cmp_ = pe.merge(tw, on=['periodo','recorte','porte','modalidade'], how='outer')
cmp_['dif_pp_escopo_painel_menos_mediana_inicial']=cmp_.tiss_taxa_glosa_valor_escopo_painel-cmp_.mediana_inicial
cmp_['dif_pp_escopo_painel_menos_mediana_final']=cmp_.tiss_taxa_glosa_valor_escopo_painel-cmp_.mediana_final
cmp_['dif_pp_escopo_painel_menos_media_inicial']=cmp_.tiss_taxa_glosa_valor_escopo_painel-cmp_.media_simples_inicial
cmp_['dif_pp_escopo_painel_menos_media_final']=cmp_.tiss_taxa_glosa_valor_escopo_painel-cmp_.media_simples_final
cmp_['dif_pp_escopo_painel_s1_menos_mediana_inicial']=cmp_.tiss_taxa_glosa_valor_escopo_painel_s1-cmp_.mediana_inicial
cmp_['dif_pp_escopo_painel_s1_menos_mediana_final']=cmp_.tiss_taxa_glosa_valor_escopo_painel_s1-cmp_.mediana_final
cmp_['dif_pp_escopo_painel_s1_menos_media_inicial']=cmp_.tiss_taxa_glosa_valor_escopo_painel_s1-cmp_.media_simples_inicial
cmp_['dif_pp_escopo_painel_s1_menos_media_final']=cmp_.tiss_taxa_glosa_valor_escopo_painel_s1-cmp_.media_simples_final
cmp_ = cmp_[['periodo','recorte','porte','modalidade']+[x for x in cmp_.columns if x not in ('periodo','recorte','porte','modalidade')]]
suprime(cmp_, [('n_registros_operadora', PDA_STATS+[x for x in cmp_.columns if x.startswith('dif_pp_')])]).sort_values(['periodo','recorte','porte','modalidade']).to_csv(T+'E_comparacao.csv', index=False)
# R2 contexto
c.sql(f"""copy (select case when s1 then '2025-01' else '2025-02' end semestre_periodo_pda, porte, modalidade, count(*) eventos_bruto, count(*) filter(where r2) eventos_r2,
 sum(inf) informado_bruto, sum(inf) filter(where r2) informado_r2, sum(glosa) glosa_bruta, sum(glosa) filter(where r2) glosa_r2,
 sum(inf) filter(where r2)/nullif(sum(inf),0) prop_r2_informado_bruto, sum(glosa) filter(where r2)/nullif(sum(glosa),0) prop_r2_glosa_bruta,
 sum(glosa)/nullif(sum(inf),0) taxa_valor_bruta, sum(glosa) filter(where not r2)/nullif(sum(inf) filter(where not r2),0) taxa_valor_principal
 from t group by all order by all) to '{T}E_tiss_r2_contexto.csv' (header)""")
rows=[]
vv = cmp_[cmp_.mediana_inicial.notna()].copy()
for nome, sub in [('todos_os_recortes', vv)]+[(r, vv[vv.recorte==r]) for r in ['total','porte','modalidade','porte_x_modalidade']]:
    for pop in ['escopo_painel','escopo_painel_s1']:
        col = 'tiss_taxa_glosa_valor_'+pop; x = sub[sub[col].notna()]
        rows.append(dict(recortes=nome, escopo=pop, n_com_valor_nas_duas_bases=len(x), n_tiss_maior_mediana_inicial=int((x[col]>x.mediana_inicial).sum()),
          n_tiss_menor_ou_igual_mediana_inicial=int((x[col]<=x.mediana_inicial).sum()), n_operadoras_pda_nos_recortes_tiss_menor_ou_igual=int(x.loc[x[col]<=x.mediana_inicial,'n_registros_operadora'].sum()),
          n_recortes_distancia_diminui_com_s1=None))
    y = sub[sub.tiss_taxa_glosa_valor_escopo_painel.notna() & sub.tiss_taxa_glosa_valor_escopo_painel_s1.notna()]
    rows[-1]['n_recortes_distancia_diminui_com_s1'] = int(((y.tiss_taxa_glosa_valor_escopo_painel_s1-y.mediana_inicial).abs() < (y.tiss_taxa_glosa_valor_escopo_painel-y.mediana_inicial).abs()).sum())
pd.DataFrame(rows).to_csv(T+'E_contagem_recortes.csv', index=False)
dif = [
 ('reembolso (guias origem 4)','PDA exclui','TISS aberto não tem campo de origem da guia; não é possível excluir','não reproduzível'),
 ('valor preestabelecido','PDA exclui','TISS: LG_VALOR_PREESTABELECIDO=1 excluído no escopo painel','reproduzido'),
 ('fornecimento direto de itens','PDA exclui','TISS tem VL_ITEM_PAGO_FORNECEDOR no DET, mas o evento não é separado; não excluído','não reproduzível no evento'),
 ('rede própria de mesmo CNPJ (pago zero, informado por rateio)','PDA exclui','não observável no TISS aberto (sem CNPJ); a maioria dos eventos com pago=0 e glosa=0 não é fechada (exceto 47.805 com informado <= R$ 1; A_cascata_total.csv) e sai do escopo painel por esse critério','parcial (via fechado)'),
 ('operadora intermediária','PDA exclui','não observável','não reproduzível'),
 ('guia fechada (pago+glosa >= informado-1)','PDA usa na glosa inicial/final','TISS: critério aplicado ao EVENTO (não à guia)','reproduzido no evento'),
 ('tipo de atendimento','PDA: ficha não restringe a hospitalar (inclui ambulatorial: consulta, SP/SADT etc.) — inferência pela ausência de filtro','TISS hospitalar: só eventos de internação','difere'),
 ('unidade de análise','PDA: guia, publicado por operadora × semestre (%)','TISS: evento de internação, que pode reunir várias guias','difere'),
 ('agregação','PDA: mediana/média simples entre operadoras (cada operadora pesa igual)','TISS: taxa ponderada em valor (operadora grande pesa mais); sem identificação de operadora','difere'),
 ('glosa inicial × final','PDA publica as duas','VL_EVENTO_GLOSA: dicionário não diz se é inicial ou final; comparado com as duas','indeterminado'),
 ('período','PDA: semestre (CD_PERIODO); a ficha diz apenas "no período" e não define a data de referência da glosa inicial/final','TISS: ANO_MES_EVENTO (mês de ocorrência)','difere'),
 ('cobertura','PDA: operadoras com valor válido','TISS aberto: depende do envio das operadoras; completude não observável','não comparável'),
 ('erro de escala R2','n/a','eventos R2 fora do escopo; concentração em Seguradora/Grande e set–nov/2025 (ver E_tiss_r2_contexto.csv)','ver arquivo'),
]
pd.DataFrame(dif, columns=['tema','PDA_057','TISS_aberto','situacao']).to_csv(T+'E_diferencas_escopo.csv', index=False)
cleanup_tmp('_tmp_a')
pd.set_option('display.width',250); pd.set_option('display.max_columns',40)
print(est[est.recorte.isin(['total','porte','modalidade'])][['periodo','recorte','porte','modalidade','n_registros_operadora','n_validas_inicial','mediana_inicial','media_simples_inicial','mediana_final','media_simples_final']].to_string())
print(cmp_[(cmp_.recorte=='modalidade')|(cmp_.recorte=='total')][['periodo','recorte','modalidade','mediana_inicial','mediana_final','tiss_taxa_glosa_valor_escopo_painel','tiss_taxa_glosa_valor_principal','tiss_taxa_glosa_valor_s1']].to_string())
print(sal[(sal.recorte=='porte_x_modalidade')][['porte','modalidade','n_registros_operadora_2025_01','n_registros_operadora_2025_02','delta_pp_mediana_inicial','delta_pp_media_simples_inicial','delta_pp_mediana_final','delta_pp_media_simples_final']].to_string())
