"""Análise H — Taxa de glosa por dimensões clínicas/contratuais (TISS hospitalar 2025, ANS). Descritiva; sem leitura causal.

Rodar: python analysis/15_H_clinicas.py   (duckdb + pandas; memory_limit 7GB, threads 6)

POPULAÇÕES: principal (sem R2) e S1 (principal e informado < R$ 1 mi), colunas com prefixo p_ e s1_. Valores em R$ sem arredondar.
UNIDADE: evento de internação do CONS. Todos os valores vêm do CONS; o REM só classifica o evento (uma linha por evento, sem somar valores após join).
COLUNAS (por prefixo p_/s1_): n_eventos; soma_informado/pago/glosa; taxa_glosa_valor = Σ glosa/Σ informado; taxa_glosa_numero = eventos com glosa>0 / eventos;
  ticket_medio_informado e ticket_medio_pago (média por evento); mediana_informado/pago; para 'pago sem glosa' (glosa=0 e pago>0) e 'pago com glosa'
  (glosa>0 e pago>0): n, ticket_medio_informado, mediana_informado, ticket_medio_pago, mediana_pago. prop_eventos_principal = classe / total.
DIMENSÕES E ARQUIVOS
  H_carater_atendimento.csv   CD_CARATER_ATENDIMENTO (rótulos: tabela_23); vazio = 'sem_informacao'.
  H_tipo_internacao.csv       CD_TIPO_INTERNACAO (tabela_57); vazio = 'sem_informacao'.
  H_regime_internacao.csv     CD_REGIME_INTERNACAO (tabela_41); vazio = 'sem_informacao'.
  H_capitulo_cid10.csv        capítulo CID-10 (I–XXII) do CID_1 pelo prefixo de 3 caracteres (letra+2 dígitos); CID_1 vazio = 'sem_CID_1';
                              prefixo fora do mapa = 'fora_do_mapa'. O mapa está em H_mapa_capitulos_cid10.csv.
  H_modelo_remuneracao.csv    por evento, a partir do REM: 'unico_<código>' se todas as linhas do evento têm o mesmo CD_MODELO_REMUNERACAO,
                              'misto' se há 2+ códigos distintos, 'sem_REM' se o evento não tem linha no REM. Código TUSS 79 sem tabela local: só o código
                              é mostrado (rotulo = 'sem tabela local'). Linhas do REM com código nulo seriam ignoradas na classificação (verificado: nenhuma).
"""
import duckdb, pandas as pd
from _paths import TABLES, duck_settings, register_views, cleanup_tmp, DICT
T = f'{TABLES}/'; D = f'{DICT}/tiss_dominio/'
c = duckdb.connect(); c.sql(duck_settings('7GB', 6, '_tmp_a')); register_views(c)
CH = [('I','Algumas doenças infecciosas e parasitárias','A00','B99'),('II','Neoplasias [tumores]','C00','D48'),
 ('III','Doenças do sangue e dos órgãos hematopoéticos e alguns transtornos imunitários','D50','D89'),('IV','Doenças endócrinas, nutricionais e metabólicas','E00','E90'),
 ('V','Transtornos mentais e comportamentais','F00','F99'),('VI','Doenças do sistema nervoso','G00','G99'),('VII','Doenças do olho e anexos','H00','H59'),
 ('VIII','Doenças do ouvido e da apófise mastoide','H60','H95'),('IX','Doenças do aparelho circulatório','I00','I99'),('X','Doenças do aparelho respiratório','J00','J99'),
 ('XI','Doenças do aparelho digestivo','K00','K93'),('XII','Doenças da pele e do tecido subcutâneo','L00','L99'),('XIII','Doenças do sistema osteomuscular e do tecido conjuntivo','M00','M99'),
 ('XIV','Doenças do aparelho geniturinário','N00','N99'),('XV','Gravidez, parto e puerpério','O00','O99'),('XVI','Algumas afecções originadas no período perinatal','P00','P96'),
 ('XVII','Malformações congênitas, deformidades e anomalias cromossômicas','Q00','Q99'),('XVIII','Sintomas, sinais e achados anormais de exames clínicos e de laboratório','R00','R99'),
 ('XIX','Lesões, envenenamento e algumas outras consequências de causas externas','S00','T98'),('XX','Causas externas de morbidade e de mortalidade','V01','Y98'),
 ('XXI','Fatores que influenciam o estado de saúde e o contato com serviços de saúde','Z00','Z99'),('XXII','Códigos para propósitos especiais','U00','U99')]
mp = pd.DataFrame(CH, columns=['capitulo','descricao','de_prefixo','ate_prefixo']); mp.to_csv(T+'H_mapa_capitulos_cid10.csv', index=False)
c.register('mp', mp)
lab = {}
for k,f in [('car','tabela_23_carater_atendimento.csv'),('tip','tabela_57_tipo_internacao.csv'),('reg','tabela_41_regime_internacao.csv')]:
    lab[k] = pd.read_csv(D+f, dtype=str)[['codigo','descricao']]; c.register('lab_'+k, lab[k])
c.sql("""create table rem_ev as select ID_EVENTO_ATENCAO_SAUDE id, count(distinct CD_MODELO_REMUNERACAO) n_mod, min(CD_MODELO_REMUNERACAO) cod
  from rem_pq where CD_MODELO_REMUNERACAO is not null group by 1""")
c.sql("""create table ev as select c.CD_CARATER_ATENDIMENTO car, c.CD_TIPO_INTERNACAO tip, c.CD_REGIME_INTERNACAO reg, left(c.CID_1,3) cid3,
  c.VL_EVENTO_INFORMADO inf, c.VL_EVENTO_PAGO pago, c.VL_EVENTO_GLOSA glosa, (c.VL_EVENTO_INFORMADO>=1000000) g1mi,
  case when r.id is null then 'sem_REM' when r.n_mod=1 then 'unico_'||r.cod else 'misto' end rem
  from cons_pq c join flags_pq f using (ID_EVENTO_ATENCAO_SAUDE)
  left join rem_ev r on r.id=c.ID_EVENTO_ATENCAO_SAUDE where not coalesce(f.evento_escala,false)""")
c.sql("""create table ev2 as select ev.*, coalesce(mp.capitulo, case when cid3 is null then 'sem_CID_1' else 'fora_do_mapa' end) cap
  from ev left join mp on ev.cid3 between mp.de_prefixo and mp.ate_prefixo""")
print('linhas ev vs ev2 (sem duplicar):', c.sql("select (select count(*) from ev),(select count(*) from ev2)").fetchall())
def met(w, pre):
    out = [f"count(*) filter(where {w}) {pre}_n_eventos", f"sum(inf) filter(where {w}) {pre}_soma_informado", f"sum(pago) filter(where {w}) {pre}_soma_pago", f"sum(glosa) filter(where {w}) {pre}_soma_glosa",
      f"sum(glosa) filter(where {w})/nullif(sum(inf) filter(where {w}),0) {pre}_taxa_glosa_valor", f"count(*) filter(where {w} and glosa>0)::double/nullif(count(*) filter(where {w}),0) {pre}_taxa_glosa_numero",
      f"avg(inf) filter(where {w}) {pre}_ticket_medio_informado", f"median(inf) filter(where {w}) {pre}_mediana_informado", f"avg(pago) filter(where {w}) {pre}_ticket_medio_pago", f"median(pago) filter(where {w}) {pre}_mediana_pago"]
    for nm, cond in [('pago_sem_glosa','glosa=0 and pago>0'),('pago_com_glosa','glosa>0 and pago>0')]:
        ww = f"{w} and {cond}"
        out += [f"count(*) filter(where {ww}) {pre}_{nm}_n", f"avg(inf) filter(where {ww}) {pre}_{nm}_ticket_medio_informado", f"median(inf) filter(where {ww}) {pre}_{nm}_mediana_informado",
                f"avg(pago) filter(where {ww}) {pre}_{nm}_ticket_medio_pago", f"median(pago) filter(where {ww}) {pre}_{nm}_mediana_pago"]
    return ", ".join(out)
MET = met('true','p')+", "+met('not g1mi','s1')
def run(col, fname, labels=None, order=None):
    d = c.sql(f"select coalesce({col},'sem_informacao') codigo, {MET} from ev2 group by 1").df()
    tot = d.p_n_eventos.sum()
    if labels is not None:
        d = d.merge(labels.rename(columns={'codigo':'codigo','descricao':'rotulo'}), on='codigo', how='left'); d['rotulo']=d.rotulo.fillna(d.codigo.where(d.codigo=='sem_informacao','codigo_sem_rotulo'))
    d['prop_eventos_principal']=d.p_n_eventos/tot
    cols=['codigo']+(['rotulo'] if 'rotulo' in d else [])+['prop_eventos_principal']+[x for x in d.columns if x not in ('codigo','rotulo','prop_eventos_principal')]
    d=d[cols]; d = d.sort_values('codigo', key=order) if order else d.sort_values('codigo')
    d.to_csv(T+fname, index=False); return d
run('car','H_carater_atendimento.csv',lab['car']); run('tip','H_tipo_internacao.csv',lab['tip']); run('reg','H_regime_internacao.csv',lab['reg'])
ordc = {r[0]:i for i,r in enumerate(CH)}; ordc.update({'fora_do_mapa':98,'sem_CID_1':99})
d = run('cap','H_capitulo_cid10.csv', order=lambda s: s.map(ordc))
dm = run('rem','H_modelo_remuneracao.csv')
dm.insert(1,'rotulo',dm.codigo.map(lambda x: 'sem tabela local' if x.startswith('unico_') else ('2+ códigos distintos no evento' if x=='misto' else 'evento sem linha no REM')))
dm.to_csv(T+'H_modelo_remuneracao.csv', index=False)
cleanup_tmp('_tmp_a')
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
for f in ['H_carater_atendimento','H_tipo_internacao','H_regime_internacao','H_capitulo_cid10','H_modelo_remuneracao']:
    x=pd.read_csv(T+f+'.csv'); print('==',f); print(x[['codigo','prop_eventos_principal','p_n_eventos','p_taxa_glosa_valor','s1_taxa_glosa_valor','p_taxa_glosa_numero']].to_string())
