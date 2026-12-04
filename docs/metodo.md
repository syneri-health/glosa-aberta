# Método e reprodução

Para quem queira refazer o estudo. Caminhos relativos à raiz do repositório; os dados ficam em `$GLOSA_DATA_DIR` (padrão `./data`), fora do git. Resultados em `results/tables/`; texto em `docs/relatorio.md`; limites em `docs/limites.md`.

## 1. Fontes e versões

Lista completa, com URL, data do servidor (Last-Modified), tamanho e SHA-256, em `manifest/MANIFESTO.csv` (989 linhas de dados).

| Fonte | Versão usada | Como entra |
|---|---|---|
| TISS aberto, HOSPITALAR 2025 (CONS, DET, REM), 27 UFs por 12 meses por 3 tipos | 972 zips, todos com data de servidor de 09/11/2026 (22:46 GMT) | `scripts/download.py --source ans`, de `dadosabertos.ans.gov.br/FTP/PDA/TISS/HOSPITALAR/2025/<UF>/`; ou o snapshot de parquets do Release v1.0.0 (`--source release`) |
| Dicionário de variáveis do TISS (a partir de 2023) | `.ods` de 11/11/2026 (20.141 bytes) | `scripts/download.py --source ans`; leitura em `docs/dicionario.md` |
| PDA 057, Painel de Indicadores de Glosa | CSV e dicionário de 27/07/2026 | `scripts/download.py --source ans` (também em `make download-release`) |
| Ficha técnica do PDA 057 | PDF do gov.br, baixado em 18/11/2026 | `scripts/download.py --source ans`; leitura em `docs/dicionario.md` |
| CNES, ST e LT, competência 202609 | Parquet nacional convertido dos arquivos do FTP do DATASUS (cópia de 22/10/2026) | Opcional, só para a análise G. Colocar em `$GLOSA_DATA_DIR/external/cnes/` (`ST_202609_brasil.parquet`, `LT_202609_brasil.parquet`). SHA-256 da cópia usada no manifesto |
| TUSS 22, TUSS 64 e "Demais terminologias", versão 202609 | Pacote oficial da ANS (Padrão TISS, Representação de Conceitos em Saúde) | Opcional, só rótulo de nome (não entra em cálculo). Colocar em `$GLOSA_DATA_DIR/external/tuss_202609/` |
| Tabelas de domínio do Padrão TISS 4.03.00 (tabelas 23, 41 e 57) | Transcrição de `tissSimpleTypesV4_03_00.xsd` | No repositório, em `dictionary/tiss_dominio/`. Só rótulos de caráter, tipo e regime de internação |

**Decisão de não reuso.** Uma cópia local anterior do TISS (22/10/2026) não foi usada: é de outra edição (o zip de TO 2025-12 CONS tinha 19.083 bytes e o do servidor 38 KB) e o cabeçalho tinha 24 colunas, sem `VL_EVENTO_INFORMADO`, `VL_EVENTO_PAGO` nem `VL_EVENTO_GLOSA` (a edição de 09/11/2026 tem 27).

**CNES e TUSS.** As competências usadas (CNES 202609, TUSS 202609) precisam ser obtidas no DATASUS e na ANS; não foi verificado se competências antigas continuam disponíveis. Sem elas, `make analyze` pula a análise G e a coluna de rótulo das tabelas C, e as tabelas publicadas dessas partes ficam como estão.

## 2. Coleta

- `scripts/download.py --source ans` baixa os arquivos listados em `manifest/MANIFESTO.csv` para `$GLOSA_DATA_DIR/ans/` (o caminho espelha o que vem depois de `/FTP/PDA/`), com até 3 tentativas e 6 downloads em paralelo, e confere o SHA-256 de cada um. A ANS republica e sobrescreve arquivos: SHA-256 diferente quer dizer edição diferente.
- `scripts/download.py --source release` baixa os três parquets do snapshot e confere contra `data/SHA256SUMS`. É o caminho para reproduzir exatamente estes números.
- `scripts/list_remote.py <saida.csv>` lista o que está hoje no servidor da ANS (nome, data e tamanho do índice), para comparar com o manifesto.
- `scripts/grupos_tuss63.py <pasta>` extrai código e nome dos grupos da tabela 63 da TUSS 64 para `dictionary/grupos_tuss63.csv`. Só rótulo.
- No estudo original, a coleta de 18/11/2026 baixou 980 de 980 arquivos (972 zips, dicionários e 5 CSV do PDA 057).

## 3. Extração

`scripts/extract.py` extrai cada zip para `$GLOSA_DATA_DIR/extracted/` (1 CSV por zip; 972 membros; cerca de 6,4 GB) e registra cabeçalho, codificação e BOM em `$GLOSA_DATA_DIR/extracted/cabecalhos.csv`. Medido: UTF-8 sem BOM, fim de linha CRLF, texto entre aspas, números sem aspas, vírgula decimal. Cabeçalho idêntico em todas as UFs e meses por tipo: CONS 27 colunas, DET 14, REM 3. Três arquivos acusaram erro de codificação na amostra de 200 KB por corte no meio de um caractere; `iconv` no arquivo inteiro confirmou UTF-8.

## 4. Esquema, tipos e prova de contagem

`scripts/convert.py` converte os 972 CSV em três parquets (`cons.parquet`, `det.parquet`, `rem.parquet`, em `$GLOSA_DATA_DIR/parquet/`) com leitura **estrita** (sem `ignore_errors`; qualquer anomalia aborta). Colunas extras de proveniência: `ARQ_UF`, `ARQ_ANOMES`, `ARQ_NOME` (nome do arquivo de origem). O snapshot do Release traz os mesmos dados sem essas três colunas, que nenhuma análise usa (`data/README.md`).

- `ID_EVENTO_ATENCAO_SAUDE` e `ID_PLANO`: BIGINT (medido antes da conversão: ID com exatamente 10 dígitos numéricos, `ID_PLANO` com 6 ou 7).
- Valores monetários: DECIMAL(18,2). **Exceção medida:** `QT_ITEM_EVENTO_INFORMADO` e `QT_ITEM_EVENTO_PAGO` do DET têm até 4 casas decimais (11.034 e 8.289 linhas com 3 ou 4 casas), por isso DECIMAL(18,4). Com 2 casas haveria arredondamento silencioso.
- Texto vazio entre aspas é lido como NULL (conferido: 0 strings vazias no parquet).
- **Prova de contagem** (`CONTAGEM_ARQUIVOS.csv`, 972 linhas, todas OK): linhas físicas menos 1 do CSV igual às linhas do parquet em cada arquivo; fim de linha uniforme; arquivo terminado em LF. Totais: CONS 8.004.199, DET 67.815.363, REM 8.218.175 linhas, iguais em CSV e parquet. Soma de `VL_EVENTO_GLOSA` no CSV lido como texto igual à do parquet (R$ 457.556.211.170,37).

## 5. Perfil

`scripts/profile.py` (opcional, `make profile`) produz `PERFIL.md` e arquivos `perfil_*.csv` em `$GLOSA_DATA_DIR/profile/`, fora do repositório: linhas por UF e mês, nulos, zeros, negativos, mínimos, máximos e somas por coluna, coerência nome do arquivo e conteúdo, duplicatas, integridade referencial, distribuições. Não remove nem interpreta. Fatos de perfil usados: CONS sem ID repetido (8.004.199 IDs distintos, 0 repetidos dentro ou entre arquivos); DET com 374.909 linhas excedentes idênticas a outra (não removidas); CONS sem REM, 704.472 eventos; 0 divergência entre UF e mês do arquivo e do conteúdo; município do prestador vazio em 3.159 linhas (omissão deliberada da ANS).

## 6. Regras de qualidade e escopo

Registradas em `docs/definicoes.md`. O texto original foi escrito antes dos resultados de B a E; as mudanças entraram por emenda datada (ver a nota sobre R2 e S1 abaixo).

- **R1 (item em escala 1.000 vezes):** item com pago maior que zero e informado dividido por pago entre 999 e 1.001. Medido: 132.940 itens com razão da ordem de 10³, 84.284 exatamente 1.000 vezes (`q1_razao_item_inf_pago.csv`).
- **R2 (evento "valor informado não mensurável"):** evento com ao menos um item R1. 23.902 eventos. Fica fora de numerador e denominador em B a H. Não é corrigido (dividir o informado por 1.000 não recupera a glosa).
- **Principal:** todos os eventos menos R2 (7.980.297).
- **S1:** principal menos eventos com informado maior ou igual a R$ 1.000.000 (7.975.313). A regra não usa a glosa. Reportada ao lado do principal em todo resultado em valor.
- **Fechado (ficha do PDA 057):** `VL_EVENTO_PAGO + VL_EVENTO_GLOSA >= VL_EVENTO_INFORMADO - 1`, aplicado ao evento (a ficha aplica à guia).
- **Nota sobre R2 e S1.** As regras R1, R2 e S1 foram definidas por emenda depois de medir a qualidade do dado e de ver as taxas de topo (Emenda 1 gravada cerca de 1 minuto depois de `q5_cenarios_taxa_glosa.csv`; Emenda 3 escrita depois dos resultados e da leitura adversarial). Não são pré-registro estrito. Mitigação: sensibilidade a limiar (`D_limiares_informado.csv`: R$ 250 mil, 500 mil, 1 mi, 2 mi, 5 mi, 10 mi e sem corte, por ano e semestre). Leitura principal da taxa em valor: faixa 6,6% a 7,2% (R$ 250 mil a R$ 5 mi), S1 (6,9%) como referência e 12,4% sem corte ao lado. Não se exclui por glosa (seleção pelo desfecho).
- **Escopo painel (E):** principal, `LG_VALOR_PREESTABELECIDO = 0` e fechado. Reproduz só em parte o escopo da ficha (reembolso, rede própria, fornecimento direto e operadora intermediária não são observáveis). Variante `escopo_painel_s1` acrescenta o corte S1.
- **Outliers (D):** informado acima do percentil 99,9 (calculado depois de retirar R2, R$ 588.603,95, `quantile_cont`), ou informado menor ou igual a zero, ou glosa maior que o informado, ou pago maior que 2 vezes o informado.
- **DET sem valor:** 2.618.714 linhas (528.344 eventos) com informado e pago nulos; ficam fora da soma da ABC.
- **Coerência DET e CONS (`q7_coerencia_det_cons.csv`):** soma do informado dos itens igual à do evento em 99,2% dos eventos; soma do pago, em 99,99996%; `VL_ITEM_PAGO_FORNECEDOR` não está somado ao pago do item. Logo os valores do item são totais e o critério 2 da ABC é interpretável.

## 7. Definições e fórmulas por análise

Notação: *inf* = `VL_EVENTO_INFORMADO`; *pago* = `VL_EVENTO_PAGO`; *glosa* = `VL_EVENTO_GLOSA`.

- **Taxa em valor:** Σ glosa ÷ Σ inf no recorte. **Taxa em número:** eventos com glosa > 0 ÷ eventos.
- **Grupos:** pago sem glosa = glosa = 0 e pago > 0; pago com glosa = glosa > 0 e pago > 0; demais combinações reportadas à parte (nenhum evento com glosa ou pago negativo).
- **Ticket médio:** média por evento de inf (principal) e de pago; mediana das duas. Mediana com `median()` do DuckDB (interpolação contínua).
- **A, reconciliação:** resíduo = inf − pago − glosa; fração da diferença corresponde à glosa = glosa ÷ (inf − pago). Cascata de classes, cada evento na primeira que o pega: pago = 0 e glosa = 0; valor preestabelecido; item com `IND_PACOTE = 1` no DET; `VL_ITEM_PAGO_FORNECEDOR > 0`; pago > inf; restante. No bruto, a classe 0 (R2) vem antes.
- **B, eventos:** recortes total, porte, modalidade (`NM_MODALIDADE`) e UF do prestador; percentual glosado = glosa ÷ inf nos eventos com glosa e inf > 0; faixas [0, 1%), [1%, 10%), [10%, 50%), [50%, 99%), 99% ou mais; eventos com inf menor ou igual a zero e glosa positiva em linha à parte (118).
- **C, curva ABC:** chave = (`CD_TABELA_REFERENCIA`, `CD_PROCEDIMENTO`). Critério 1: Σ `VL_ITEM_EVENTO_INFORMADO` por chave, separadamente para itens de eventos com glosa e sem glosa. Critério 2: para itens com pago do item > 0, d = informado do item − pago do item; reporta-se Σ max(d, 0) (curva) e Σ d líquida. Ordem decrescente de valor, desempate por tabela e código; classe A = chaves com percentual acumulado (inclusive) menor ou igual a 80%, B até 95%, C o restante (a chave que cruza 80% entra em B). Cenários: principal, `sem_tratamento` (sem `IND_TABELA_PROPRIA = 1`, tabelas 90 e 98, `IND_PACOTE = 1` e eventos com valor preestabelecido), `sem_trat_sem63` (idem e sem tabela 63) e S1. Sensibilidade `c1_com_ge1pct` (evento com glosa de 1% ou mais). Sobreposição de chaves da classe A e correlação de postos de Spearman nas chaves comuns.
- **D, sensibilidade:** cenários principal, S1, sem outliers, cada um por semestre (2025-01 a 06 e 2025-07 a 12) e com o critério "evento com glosa" trocado por glosa ≥ 1% do inf (`crit1pct`). Diferenças em pontos percentuais contra o principal do ano e contra a base do cenário.
- **E, PDA 057:** períodos 2025-01 e 2025-02 (lidos como semestres de janeiro a junho e de julho a dezembro; a ficha não define a data de referência), segmentação "Operadora Médico-Hospitalar". Estatística do PDA: mediana, média simples e quartis entre operadoras, em pontos percentuais como publicado (valor "-" tratado como inválido; nenhum encontrado em 2025 médico-hospitalar). TISS: taxa ponderada nas populações escopo painel, escopo painel S1, principal, principal sem valor preestabelecido e S1. Mapeamento de porte e modalidade em `E_mapeamento_porte_modalidade.csv` (porte "Não Informado" do PDA sem equivalente; "SEM BENEFICIÁRIOS" do TISS sem equivalente no PDA).
- **G, item 5:** evento ligado ao município do prestador (`CD_MUNICIPIO_PRESTADOR`, 6 dígitos IBGE) e ao perfil dos hospitais do município no CNES ST 202609 (hospital = `TP_UNID` 05 ou 07; natureza pelo 1º dígito de `NAT_JUR`: 1 pública, 2 empresarial, 3 sem fins lucrativos). Leitos = Σ `QT_EXIST` do LT 202609 (o campo `LEITHOSP` do ST é indicador 0 ou 1, não contagem: desvio registrado). Perfil só entre municípios com 4 ou mais hospitais; natureza predominante quando 2/3 ou mais dos hospitais são de um grupo, senão mista. Universo: municípios com hospital 05 ou 07 e ao menos um evento da população principal. Regra de publicação: nenhuma linha por município; classe com menos de 4 municípios é fundida ao agregado; lista por município só em `$GLOSA_DATA_DIR/internal/`, fora do repositório (não publicada).
- **H, dimensões clínicas:** caráter de atendimento, tipo e regime de internação, capítulo da CID-10 do primeiro diagnóstico (prefixo de 3 caracteres; mapa em `H_mapa_capitulos_cid10.csv`) e modelo de remuneração do REM (único por código, misto, sem REM). O REM só classifica o evento; os valores vêm do CONS, nunca somados após junção.

## 8. Ordem de execução

Executar a partir da raiz do repositório. O `Makefile` encadeia tudo; cada alvo tem um comentário curto no próprio arquivo.

| Ordem | Comando | Faz | Saída principal |
|---:|---|---|---|
| 1 | `scripts/download.py --source ans` ou `--source release` | Download com conferência de SHA-256 | `$GLOSA_DATA_DIR/ans/` ou `$GLOSA_DATA_DIR/parquet/` |
| 2 | `scripts/extract.py` | Extração (não precisa com o snapshot) | `$GLOSA_DATA_DIR/extracted/` |
| 3 | `scripts/convert.py` | CSV para parquet com prova de contagem (não precisa com o snapshot) | `$GLOSA_DATA_DIR/parquet/` |
| 4 | `scripts/profile.py` | Perfil descritivo (opcional) | `$GLOSA_DATA_DIR/profile/` |
| 5 | `analysis/01_qualidade_escala.py` | R1, R2, fechado | `$GLOSA_DATA_DIR/derived/flags_evento.parquet`, `q1` a `q7` |
| 6 | `analysis/10_A_reconciliacao.py` | Análise A | `A_*.csv` |
| 7 | `analysis/11_B_glosa_eventos.py` | Análise B | `B_*.csv` |
| 8 | `analysis/12_D_sensibilidade.py` | Análise D | `D_*.csv` |
| 9 | `analysis/13_E_pda057.py` | Análise E (precisa do PDA 057) | `E_*.csv` |
| 10 | `analysis/14_G_item5_cnes.py` | Item 5 (G; precisa do CNES, opcional) | `G_*.csv`; a lista por município vai para `$GLOSA_DATA_DIR/internal/` e não é publicada |
| 11 | `analysis/15_H_clinicas.py` | Análise H | `H_*.csv` |
| 12 | `analysis/16_D_limiares.py` | Limiares de informado, eventos de R$ 1 mi ou mais, taxa por UF, pago zero e glosa zero em S1, peso da tabela 98 em S1 | `D_limiares_informado.csv`, `D_eventos_ge1mi_glosa99.csv`, `D_taxa_por_uf_principal_s1.csv`, `D_pago0_glosa0_s1.csv`, `B_peso_tabela98_s1.csv` |
| 13 | `analysis/20_C_abc.py` | Análise C | `C_*.csv` |
| 14 | `analysis/21_C_rotulos.py` | Rótulos TUSS nas tabelas C (precisa da TUSS, opcional) | coluna `rotulo` |
| 15 | `analysis/30_figuras.py` | Figuras F1 a F5 | `results/figures/f*.png` |
| 16 | `scripts/check_numbers.py --recalculate` | Confere os números principais (tabela, recálculo à parte e texto) | saída no terminal |

Dependências: os scripts 6 a 13 leem `flags_evento.parquet` (script 5); o 14 depende do 13; o 15 lê só os CSV de `results/tables/`. O recálculo à parte (`review/recalculate.py`) e a leitura adversarial (`review/adversarial/`) não fazem parte da cadeia de análise; o primeiro é chamado por `make check-numbers`.

Variáveis de ambiente: `GLOSA_DATA_DIR` (dados; padrão `./data`), `GLOSA_PARQUET_DIR` (parquets; padrão `$GLOSA_DATA_DIR/parquet`), `GLOSA_TABLES_DIR` e `GLOSA_FIGURES_DIR` (saídas; padrão `results/`), `GLOSA_DUCKDB_MEMORY` e `GLOSA_DUCKDB_THREADS` (limites do DuckDB; padrão de cada script: 7 GB e 6 threads na maioria). Com `GLOSA_TABLES_DIR` apontando para outra pasta, `scripts/compare_tables.py results/tables <pasta>` compara uma reexecução com as tabelas publicadas, por valor.

## 9. Ambiente do estudo original

Python 3.12.3, DuckDB 1.5.2, pandas 2.3.3 (conferidos em 18/11/2026). Sistema Linux com disco local; scripts de análise com limite de memória do DuckDB de 7 GB e 6 threads (os scripts 10 a 13 rodaram antes com 10 GB e 8 threads, e o limite foi reduzido depois sem reexecução; os números não dependem desse parâmetro). Figuras com matplotlib.

Ambiente fixado neste repositório: `requirements.txt` (DuckDB 1.5.2, pandas 2.3.3, NumPy 2.4.4, Matplotlib 3.11.2, openpyxl 3.1.5) e Python 3.12.

## 10. Tempo

No estudo original (18/11/2026): coleta de 980 arquivos em cerca de 1 minuto; conversão para parquet em cerca de 2,5 minutos; perfil em cerca de 2,5 minutos; curva ABC em cerca de 25 segundos e rótulos em cerca de 90 segundos. Uma reexecução sequencial completa, da extração dos zips às figuras, sem download, levou cerca de 5,5 minutos. Tempos medidos neste repositório estão em `docs/revisao.md`.

## 11. Como rodar tudo de novo

1. `make setup` (cria `.venv` com as versões fixadas).
2. Reprodução exata: `make download-release`. A partir da ANS (pode ter mudado): `make download && make convert`.
3. `make analyze figures` e `make check-numbers`.
4. Conferir: `CONTAGEM_ARQUIVOS.csv` com 972 linhas OK (só no caminho da ANS); totais de CONS, DET e REM iguais aos da seção 4; `q2_classes_escala.csv` com 23.902 eventos R2; `make check-numbers` sem falha.
5. Se o servidor da ANS tiver republicado os arquivos, os números mudam: `make verify-hashes` aponta os arquivos com SHA-256 diferente do manifesto.
6. Sem CNES e TUSS em `$GLOSA_DATA_DIR/external/`, as análises G e os rótulos são pulados com aviso.

Nota de reprodução: nenhuma linha é deduplicada em nenhuma etapa; as 374.909 linhas excedentes idênticas do DET permanecem na curva ABC.
