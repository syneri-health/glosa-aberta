# Dicionário de dados

## Colunas dos parquets

Os nomes e tipos são os da conversão (`scripts/convert.py`); a descrição de cada campo está no dicionário oficial da ANS (`Dicionario_de_variaveis_a_partir_de_2023.ods`, listado em `manifest/MANIFESTO.csv`). A leitura que importa para o estudo está na seção seguinte.

| Arquivo | Linhas | Colunas (tipo) |
|---|---:|---|
| `cons.parquet` (um evento de internação por linha) | 8.004.199 | `ID_EVENTO_ATENCAO_SAUDE` (BIGINT), `ID_PLANO` (BIGINT), `FAIXA_ETARIA`, `SEXO`, `CD_MUNICIPIO_BENEFICIARIO`, `PORTE`, `CD_MODALIDADE` (INTEGER), `NM_MODALIDADE`, `CD_MUNICIPIO_PRESTADOR`, `UF_PRESTADOR`, `TEMPO_DE_PERMANENCIA` (INTEGER), `ANO_MES_EVENTO`, `CD_CARATER_ATENDIMENTO`, `CD_TIPO_INTERNACAO`, `CD_REGIME_INTERNACAO`, `CD_MOTIVO_SAIDA`, `CID_1` a `CID_4`, `QT_DIARIA_ACOMPANHANTE` (DECIMAL 18,2), `QT_DIARIA_UTI` (DECIMAL 18,2), `IND_ACIDENTE_DOENCA`, `VL_EVENTO_INFORMADO`, `VL_EVENTO_PAGO`, `VL_EVENTO_GLOSA` (DECIMAL 18,2), `LG_VALOR_PREESTABELECIDO` (INTEGER). Texto como VARCHAR. |
| `det.parquet` (itens dos eventos) | 67.815.363 | `ID_EVENTO_ATENCAO_SAUDE` (BIGINT), `UF_PRESTADOR`, `TEMPO_DE_PERMANENCIA` (INTEGER), `ANO_MES_EVENTO`, `CD_PROCEDIMENTO`, `CD_TABELA_REFERENCIA`, `QT_ITEM_EVENTO_INFORMADO` (DECIMAL 18,4), `VL_ITEM_EVENTO_INFORMADO` (DECIMAL 18,2), `QT_ITEM_EVENTO_PAGO` (DECIMAL 18,4), `VL_ITEM_EVENTO_PAGO`, `VL_ITEM_PAGO_FORNECEDOR` (DECIMAL 18,2), `UNIDADE_MEDIDA`, `IND_PACOTE`, `IND_TABELA_PROPRIA` (INTEGER) |
| `rem.parquet` (modelo de remuneração por evento) | 8.218.175 | `ID_EVENTO_ATENCAO_SAUDE` (BIGINT), `CD_MODELO_REMUNERACAO`, `VL_TOTAL_REMUNERACAO` (DECIMAL 18,2) |

Os parquets gerados por `make convert` têm ainda `ARQ_UF`, `ARQ_ANOMES` e `ARQ_NOME` (arquivo de origem). O snapshot do Release não traz essas três colunas.

`CD_MUNICIPIO_BENEFICIARIO`, `CD_MUNICIPIO_PRESTADOR` e `ID_PLANO` vêm assim da ANS. Este repositório não publica nenhuma tabela por município, por plano ou por operadora.

## Leitura do dicionário e da ficha técnica

Fontes lidas em 2026-11-18 (todas listadas, com URL e SHA-256, em `manifest/MANIFESTO.csv`):

- `Dicionario_de_variaveis_a_partir_de_2023.ods` (servidor: 11/11/2026, 20 KB). Abas: Informações gerais, Ambulatorial CONS, Ambulatorial DET, Hospitalar CONS, Hospitalar DET, Modelo Remuneração, Dados do Plano.
- `dicionario-pda-057-indicadores_de_glosa.ods` (27/07/2026; data interna 15/10/2025).
- `indicadores_do_painel_de_glosa.pdf` (ficha técnica do PDA 057, gov.br).

### O que o dicionário confirma (fato, lido)

| Ponto | O que diz o dicionário | Consequência |
|---|---|---|
| Unidade do CONS | Um **evento de internação** existe quando há Guia de Resumo de Internação; pode reunir várias guias de resumo, honorários e SP/SADT, unidas pelo número de solicitação de internação. | A glosa é medida **por evento (internação)**, não por guia nem por item. |
| `VL_EVENTO_INFORMADO` | Valor total da despesa informada cobrada pelo prestador no evento (diárias, fornecedores, materiais, medicamentos, OPME, taxas, procedimentos, itens de tabela própria). | Denominador natural da taxa de glosa. |
| `VL_EVENTO_PAGO` | Valor total efetivamente pago pela operadora ao prestador no evento. |, |
| `VL_EVENTO_GLOSA` | "Valor total da cobrança informada pelo prestador cujo pagamento foi recusado pela operadora após sua análise." | **Campo novo, presente**. O dicionário não diz se é glosa inicial ou final, nem se considera recurso. Não há motivo de glosa. |
| `LG_VALOR_PREESTABELECIDO` | 1 = remuneração por contrato de valor preestabelecido (independe da realização de serviços). | Nesses eventos "pago" não tem o mesmo sentido; tratar à parte. |
| Operadora | Só `PORTE` (GRANDE ≥100 mil vínculos; MÉDIO 20 mil–99.999; PEQUENO <20 mil; SEM BENEFICIÁRIOS) e `CD_MODALIDADE`/`NM_MODALIDADE`. **Sem registro ANS nem nome.** | Não há análise por operadora. |
| Prestador | Só `CD_MUNICIPIO_PRESTADOR` (IBGE 6 dígitos) e `UF_PRESTADOR`. **Sem CNES nem CNPJ.** O município é **omitido** quando o município teve um único prestador hospitalar no ano. | Não há análise por hospital. Município vazio é omissão deliberada, não erro. |
| Plano | `ID_PLANO` é número criado só para divulgação; não liga a outros sistemas da ANS (liga à planilha "Dados do Plano"). | Não usado. |
| DET | Itens por evento: `CD_PROCEDIMENTO` (TUSS 19, 20, 22 ou grupos TUSS 63), `CD_TABELA_REFERENCIA`; tabelas 90 e 98 são **pacotes criados pelas operadoras**. `IND_TABELA_PROPRIA`=1: código criado pela operadora, **não identifica o procedimento**. `IND_PACOTE`=1: item parte de pacote. | Curva ABC por (tabela, código), com tabela própria e pacotes à parte. |
| `VL_ITEM_EVENTO_INFORMADO` / `_PAGO` | "Valor total informado/pago ... referente aos procedimentos/itens"; observação: "os valores informados [pagos] do evento são iguais às somas dos valores ... de cada guia que compõe o evento". | O dicionário sugere que os valores do item são **totais** (não unitários). A coerência DET×CONS precisa ser **medida** (amostra TO 2025-12 tem item com pago 3× o informado). |
| `VL_ITEM_PAGO_FORNECEDOR` | "Valor total pago pela operadora diretamente aos fornecedores." | Não diz se está dentro do `VL_ITEM_EVENTO_PAGO`; medir. |
| **Não há glosa por item** | O DET não tem coluna de glosa. | A ABC por glosa no item é impossível; só por proxy (ver DEFINICOES). |
| REM | `CD_MODELO_REMUNERACAO` (TUSS 79) e `VL_TOTAL_REMUNERAÇÃO` = valor informado dos itens em cada modelo do evento. Pode haver várias linhas por evento. | No arquivo a coluna se chama `VL_TOTAL_REMUNERACAO` (sem cedilha/til). |
| `TEMPO_DE_PERMANENCIA` | −1 quando não calculável; mesmo dia = 1. | −1 não é negativo inválido. |
| `ANO_MES_EVENTO` | Mês de ocorrência (aaaa-mm). | O arquivo é por mês do evento. |
| `CD_CARATER_ATENDIMENTO` | 1 eletivo, 2 urgência/emergência, vazio = sem informação. | Usado em H. |

#### Divergências entre dicionário e arquivos

- `VL_TOTAL_REMUNERAÇÃO` (dicionário) × `VL_TOTAL_REMUNERACAO` (arquivo).
- `CD_MODALIDADE` declarado com tamanho "210" (provável erro de digitação do dicionário).
- O dicionário nomeia a unidade de medida `UNIDADE_MEDIDA` (sem `CD_`), igual ao arquivo de 2025.

#### Cabeçalhos dos arquivos

Conferidos nos 972 arquivos (`scripts/extract.py` grava `cabecalhos.csv` em `$GLOSA_DATA_DIR/extracted/`): idênticos por tipo em todas as UFs e meses e iguais ao cabeçalho de referência de 18/11/2026. Não houve tratamento de layout. A edição anterior (22/10/2026) não tinha `VL_EVENTO_INFORMADO`, `VL_EVENTO_PAGO` nem `VL_EVENTO_GLOSA` no CONS (24 colunas).

### Ficha técnica do PDA 057 (fato, lido)

- Unidade: **operadora × semestre** (`CD_PERIODO` aaaa-01/aaaa-02), com `REGISTRO_OPERADORA`, porte, segmentação e modalidade. Edição de 27/07/2026 (`DT_CARGA` 2026-07-20) tem 2025-01 e 2025-02.
- Glosa inicial = soma dos **primeiros** valores de glosa ÷ soma do valor informado, **nas guias fechadas**. Glosa final = soma dos valores **finais** de glosa ÷ mesmo denominador.
- Guia fechada: pago + glosa ≥ informado − 1.
- Excluídas: guias de origem 4 (reembolso); valor preestabelecido; fornecimento direto de itens a beneficiários; rede própria de mesmo CNPJ (pago zero, informado por rateio); atendimento por operadora intermediária.
- Fonte declarada: TISS. A ficha não restringe a hospitalar: inclui guias de todos os tipos (consulta, SP/SADT, internação etc.), inferência pela ausência de filtro de tipo.
- Limitação declarada pela ANS: "A ANS não recebe os motivos das glosas".
- Os CSV publicam **só o percentual**; não há numerador nem denominador. Logo, só se calcula mediana ou média simples entre operadoras, não taxa ponderada.

### O que a base NÃO permite (consequência direta do dicionário)

1. Identificar operadora ou hospital (nem nome, nem CNES/CNPJ).
2. Saber o motivo da glosa (técnica, administrativa, contratual).
3. Atribuir glosa a item/procedimento: a glosa está só no evento.
4. Saber a origem da guia (reembolso, rede própria, intermediária), não há campo.
5. Saber se a glosa foi revertida em recurso (o campo não distingue inicial/final).
6. Cobertura: o TISS depende do envio das operadoras; a completude varia por operadora e não é observável na base.
