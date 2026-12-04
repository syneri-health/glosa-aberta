"""Análise G / Item 5 (Emenda 2) — taxa de glosa por PERFIL CNES DO MUNICÍPIO do prestador (TISS hospitalar 2025 × CNES 202609).

Rodar: python analysis/14_G_item5_cnes.py   (duckdb + pandas; memory_limit 7GB, threads 6)

LEIA ANTES: é um perfil do MUNICÍPIO, NÃO do hospital executante (análise ecológica). O CONS/DET/REM não tem CNES, CNPJ, tipo nem natureza jurídica do
prestador. Cada evento é ligado ao município do prestador (CD_MUNICIPIO_PRESTADOR, 6 dígitos IBGE = CODUFMUN do CNES) e herda o perfil dos HOSPITAIS
daquele município. O evento pode ter ocorrido em qualquer estabelecimento do município, inclusive não hospital. Nenhuma taxa aqui é "taxa de hospitais
públicos/privados/filantrópicos". Defasagem: CNES de 2026-09 × eventos de 2025. Cobertura TISS incompleta; não é estimativa nacional.

FONTES (só leitura)
  CNES ST 202609 (database_datasus/.../Estabelecimento/novos_2026-10/ST_202609_brasil.parquet): CNES, CODUFMUN, TP_UNID, NAT_JUR.
  Hospital = TP_UNID '05' (geral) ou '07' (especializado). Natureza = 1º dígito de NAT_JUR: 1 pública, 2 empresarial, 3 sem fins lucrativos; outros → 'outra'.
  CNES LT 202609 (.../Leito/novos_2026-10/LT_202609_brasil.parquet): leitos = Σ QT_EXIST (todos os TP_LEITO) por estabelecimento.
  DESVIO DO PEDIDO (registrado): ST.LEITHOSP só tem '0'/'1' (indicador, 6.264 × 372 nos hospitais), NÃO é contagem de leitos; por isso os leitos vêm do LT.
  TISS: cons.parquet + flags_evento.parquet. Populações principal (sem R2) e S1 (principal e informado < R$ 1 mi), prefixos p_ e s1_.
CLASSES DE EVENTO
  omitido_pela_ANS (CD_MUNICIPIO_PRESTADOR nulo) | sem_hospital_no_CNES (município sem hospital 05/07 no ST 202609) | municípios com hospitais, por perfil.
UNIVERSO DE MUNICÍPIOS: só os municípios com hospital 05/07 no CNES E com ao menos um evento da população principal (n_municipios, n_hospitais e leitos
  das tabelas referem-se a esse universo; municípios do CNES sem evento no TISS ficam de fora de todas as contagens).
PERFIS DE MUNICÍPIO (só entre municípios com >= 4 hospitais; abaixo disso, tudo vai para a classe agregada)
  contagem: 1 | 2–3 | 4–10 | >10 hospitais (1 e 2–3 são, por construção, municípios com < 4 hospitais, somados).
  tipo: so_gerais | so_especializados | misto.
  natureza (por nº de hospitais): predominante_publica / predominante_empresarial / predominante_sem_fins (>= 2/3 dos hospitais) | mista.
  natureza_leitos: igual, com pesos = leitos (Σ QT_EXIST); municípios com 0 leitos nos hospitais → 'sem_leitos_informados'.
REGRA DE PUBLICAÇÃO (Emenda 2): nenhuma linha por município em results/tables; classe com < 4 municípios não é publicada isolada (é fundida na classe
  agregada 'agregado_<4_hospitais_ou_perfil_raro'); municípios com < 4 hospitais só aparecem somados. A lista por município (contagens de hospitais,
  perfis) fica SÓ em $GLOSA_DATA_DIR/internal/NAO-PUBLICAR_municipios_classes_G.csv.
COLUNAS DAS MEDIDAS (p_ / s1_; n_eventos_ge1mi = eventos do principal com informado >= R$ 1 mi, os excluídos em S1; acrescentada na rodada 3): n_eventos, soma_informado/pago/glosa (R$), taxa_glosa_valor = Σ glosa/Σ informado, taxa_glosa_numero = eventos com glosa>0 /
  eventos, e para os grupos 'pago sem glosa' (glosa=0 e pago>0) e 'pago com glosa' (glosa>0 e pago>0): n, ticket_medio_informado, mediana_informado,
  ticket_medio_pago, mediana_pago. Colunas de contexto por classe: n_municipios, n_hospitais, leitos (do CNES; classes de evento sem município: vazio).
ARQUIVOS: G_contagem_classes.csv, G_perfil_tipo.csv, G_perfil_natureza.csv, G_perfil_natureza_leitos.csv, G_cruzamento_tipo_x_natureza.csv,
  G_cobertura_ligacao.csv (eventos por classe de ligação; nº de municípios), $GLOSA_DATA_DIR/internal/NAO-PUBLICAR_municipios_classes_G.csv.
"""
import duckdb, os, pandas as pd
from _paths import TABLES, duck_settings, register_views, cleanup_tmp, EXTERNAL, INTERNAL
T = f'{TABLES}/'; I = f'{INTERNAL}/'
ST = EXTERNAL/'cnes'/'ST_202609_brasil.parquet'; LT = EXTERNAL/'cnes'/'LT_202609_brasil.parquet'
if not (ST.exists() and LT.exists()):
    print(f'CNES 202609 ausente em {EXTERNAL}/cnes (opcional; ver docs/metodo.md). Análise G não executada; as tabelas G_* publicadas ficam como estão.')
    raise SystemExit(0)
c = duckdb.connect(); c.sql(duck_settings('7GB', 6, '_tmp_a')); register_views(c)
c.sql(f"""create table h as select s.CNES, s.CODUFMUN mun, s.TP_UNID tp, left(s.NAT_JUR,1) nat, coalesce(l.leitos,0) leitos
 from '{ST}' s left join (select trim(CNES) CNES, sum(try_cast(trim(QT_EXIST) as int)) leitos from '{LT}' group by 1) l on trim(s.CNES)=l.CNES
 where s.TP_UNID in ('05','07') and s.CODUFMUN is not null""")
print('CNES hospitais (todos):',c.sql("select count(*), count(distinct CNES), sum(leitos), count(distinct mun), count(*) filter(where leitos=0) from h").fetchall())
c.sql("""create table m as select mun, count(*) n_hosp, count(*) filter(where tp='05') n_ger, count(*) filter(where tp='07') n_esp,
 count(*) filter(where nat='1') n_pub, count(*) filter(where nat='2') n_emp, count(*) filter(where nat='3') n_sfl,
 sum(leitos) leitos, sum(leitos) filter(where nat='1') l_pub, sum(leitos) filter(where nat='2') l_emp, sum(leitos) filter(where nat='3') l_sfl from h
 where mun in (select distinct c.CD_MUNICIPIO_PRESTADOR from cons_pq c join flags_pq f using (ID_EVENTO_ATENCAO_SAUDE) where not coalesce(f.evento_escala,false))
 group by 1""")
AG = 'agregado_<4_hospitais_ou_perfil_raro'
def nat(n, a, b, cc, tot, sem):
    return f"""case when {tot}=0 then '{sem}' when {a}*3>=2*{tot} then 'predominante_publica' when {b}*3>=2*{tot} then 'predominante_empresarial'
      when {cc}*3>=2*{tot} then 'predominante_sem_fins' else 'mista' end"""
c.sql(f"""create table m2 as select *, case when n_hosp=1 then '1' when n_hosp<=3 then '2-3' when n_hosp<=10 then '4-10' else '>10' end classe_contagem,
 case when n_esp=0 then 'so_gerais' when n_ger=0 then 'so_especializados' else 'misto' end tipo_bruto,
 {nat('n_hosp','n_pub','n_emp','n_sfl','n_hosp','x')} nat_bruta,
 {nat('leitos','coalesce(l_pub,0)','coalesce(l_emp,0)','coalesce(l_sfl,0)','leitos','sem_leitos_informados')} natl_bruta from m""")
# aplicar regras de publicação por dimensão: <4 hospitais -> agregado; classe com <4 municípios -> agregado
def apply(col):
    c.sql(f"create or replace table m2 as select *, case when n_hosp<4 then '{AG}' else {col} end {col}_pub0 from m2")
    c.sql(f"""create or replace table m2 as select m2.*, case when {col}_pub0<>'{AG}' and k.n<4 then '{AG}' else {col}_pub0 end {col}_pub
      from m2 left join (select {col}_pub0 v, count(*) n from m2 group by 1) k on k.v=m2.{col}_pub0""")
for col in ['tipo_bruto','nat_bruta','natl_bruta']: apply(col)
c.sql(f"""create table m3 as select *, case when n_hosp<4 then '{AG}' else tipo_bruto_pub||' | '||nat_bruta_pub end cruz0 from m2""")
c.sql(f"""create table m4 as select m3.*, case when cruz0<>'{AG}' and k.n<4 then '{AG}' else cruz0 end cruz from m3 left join (select cruz0 v, count(*) n from m3 group by 1) k on k.v=m3.cruz0""")
# nota: no cruzamento, perfil raro de uma dimensão (já fundido) entra como '<AG> | ...' só se n_hosp>=4; tratar: se qualquer dimensão virou AG, cruz = AG
c.sql(f"update m4 set cruz='{AG}' where cruz like '%{AG}%'")
c.sql("""create table e as select e.CD_MUNICIPIO_PRESTADOR mun, c.VL_EVENTO_INFORMADO inf, c.VL_EVENTO_PAGO pago, c.VL_EVENTO_GLOSA glosa, (c.VL_EVENTO_INFORMADO>=1000000) g1mi
  from cons_pq c join (select ID_EVENTO_ATENCAO_SAUDE, CD_MUNICIPIO_PRESTADOR from cons_pq) e using (ID_EVENTO_ATENCAO_SAUDE)
  join flags_pq f using (ID_EVENTO_ATENCAO_SAUDE) where not coalesce(f.evento_escala,false)""")
c.sql("create table ev as select e.*, m4.* exclude (mun) from e left join m4 on m4.mun=e.mun")
c.sql("alter table ev add column lig varchar"); c.sql("update ev set lig = case when mun is null then 'omitido_pela_ANS' when n_hosp is null then 'sem_hospital_no_CNES' else 'com_hospital_no_CNES' end")
def met(w, pre):
    out = [f"count(*) filter(where {w}) {pre}_n_eventos", f"sum(inf) filter(where {w}) {pre}_soma_informado", f"sum(pago) filter(where {w}) {pre}_soma_pago",
      f"sum(glosa) filter(where {w}) {pre}_soma_glosa", f"sum(glosa) filter(where {w})/nullif(sum(inf) filter(where {w}),0) {pre}_taxa_glosa_valor",
      f"count(*) filter(where {w} and glosa>0)::double/nullif(count(*) filter(where {w}),0) {pre}_taxa_glosa_numero"]
    for nm, cond in [('pago_sem_glosa','glosa=0 and pago>0'),('pago_com_glosa','glosa>0 and pago>0')]:
        ww = f"{w} and {cond}"
        out += [f"count(*) filter(where {ww}) {pre}_{nm}_n", f"avg(inf) filter(where {ww}) {pre}_{nm}_ticket_medio_informado", f"median(inf) filter(where {ww}) {pre}_{nm}_mediana_informado",
                f"avg(pago) filter(where {ww}) {pre}_{nm}_ticket_medio_pago", f"median(pago) filter(where {ww}) {pre}_{nm}_mediana_pago"]
    return ", ".join(out)
MET = met('true','p')+", "+met('not g1mi','s1')+", count(*) filter(where g1mi) n_eventos_ge1mi"
def table(key, name, extra_ctx=True):
    """key = expressão da classe; para classes com município, calcula n_municipios/hospitais/leitos distintos a partir de m4."""
    q = f"""select {key} classe, count(distinct mun) n_municipios, {MET} from ev group by 1"""
    d = c.sql(q).df()
    return d
def ctx(keycol):
    return c.sql(f"select {keycol} classe, count(*) n_municipios_cnes, sum(n_hosp) n_hospitais, sum(leitos) leitos from m4 group by 1").df()
def publish(d, keycol, fname, order=None):
    cx = ctx(keycol)
    d = d.merge(cx, on='classe', how='left')
    d['n_municipios'] = d.n_municipios_cnes.where(d.n_municipios_cnes.notna(), d.n_municipios)
    return d
# 1) contagem + classes de ligação
ev_cnt = c.sql(f"""select case lig when 'com_hospital_no_CNES' then classe_contagem else lig end classe, lig, count(distinct mun) n_municipios_eventos, {MET} from ev group by 1,2""").df()
cx = c.sql("select classe_contagem classe, count(*) n_municipios_cnes, sum(n_hosp) n_hospitais, sum(leitos) leitos from m4 group by 1").df()
g = ev_cnt.merge(cx, on='classe', how='left'); g['n_municipios']=g.n_municipios_eventos
g = g.drop(columns=['n_municipios_cnes'])
# classes com município: <4 municípios com eventos -> não publicar isolada
chk = g[g.lig!='omitido_pela_ANS']
print(chk[['classe','n_municipios','n_hospitais','leitos','p_n_eventos']])
ordem = {'1':1,'2-3':2,'4-10':3,'>10':4,'sem_hospital_no_CNES':5,'omitido_pela_ANS':6}
g['o']=g.classe.map(ordem)
if (g[g.lig=='sem_hospital_no_CNES'].n_municipios<4).any(): print('ATENÇÃO: sem_hospital com <4 municípios')
g.sort_values('o').drop(columns=['o','lig','n_municipios_eventos']).to_csv(T+'G_contagem_classes.csv', index=False)
ec = c.sql("select lig classe_ligacao, count(*) eventos, count(distinct mun) municipios_distintos, sum(inf) soma_informado from ev group by 1 order by 1").df()
ec.loc[ec.classe_ligacao=='omitido_pela_ANS','municipios_distintos']=None
ec.to_csv(T+'G_cobertura_ligacao.csv', index=False)
# 2) perfis (só municípios com hospital)
def perfil(col, fname):
    d = c.sql(f"select {col} classe, count(distinct mun) n_municipios_eventos, {MET} from ev where lig='com_hospital_no_CNES' group by 1").df()
    cx = c.sql(f"select {col} classe, count(*) n_municipios, sum(n_hosp) n_hospitais, sum(leitos) leitos from m4 group by 1").df()
    d = d.merge(cx, on='classe', how='left').drop(columns=['n_municipios_eventos'])
    assert (d.n_municipios>=4).all(), (fname, d[['classe','n_municipios']])
    cols=['classe','n_municipios','n_hospitais','leitos']+[x for x in d.columns if x not in ('classe','n_municipios','n_hospitais','leitos')]
    d[cols].sort_values('classe').to_csv(T+fname, index=False); return d
perfil('tipo_bruto_pub','G_perfil_tipo.csv'); perfil('nat_bruta_pub','G_perfil_natureza.csv'); perfil('natl_bruta_pub','G_perfil_natureza_leitos.csv')
perfil('cruz','G_cruzamento_tipo_x_natureza.csv')
# 3) lista interna
c.sql(f"""copy (select m4.mun municipio_ibge6, n_hosp n_hospitais, n_ger n_gerais, n_esp n_especializados, n_pub, n_emp, n_sfl, leitos, classe_contagem,
 tipo_bruto tipo_perfil_bruto, nat_bruta natureza_perfil_bruto_contagem, natl_bruta natureza_perfil_bruto_leitos,
 tipo_bruto_pub tipo_perfil_publicado, nat_bruta_pub natureza_publicada_contagem, natl_bruta_pub natureza_publicada_leitos, cruz cruzamento_publicado,
 (select count(*) from ev where ev.mun=m4.mun) eventos_principal from m4 order by 1) to '{I}NAO-PUBLICAR_municipios_classes_G.csv' (header)""")
cleanup_tmp('_tmp_a'); os.chmod(I+'NAO-PUBLICAR_municipios_classes_G.csv',0o600)
pd.set_option('display.width',250); pd.set_option('display.max_columns',30)
for f in ['G_contagem_classes','G_perfil_tipo','G_perfil_natureza','G_perfil_natureza_leitos','G_cruzamento_tipo_x_natureza']:
    d=pd.read_csv(T+f+'.csv'); print('==',f); print(d[['classe','n_municipios','n_hospitais','leitos','p_n_eventos','p_taxa_glosa_valor','s1_taxa_glosa_valor','p_taxa_glosa_numero']].to_string())
print(open(T+'G_cobertura_ligacao.csv').read())
