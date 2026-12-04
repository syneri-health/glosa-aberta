# Definições do estudo

> Nota de leitura. O texto original abaixo foi escrito antes dos resultados de B a E. As regras R1, R2 e S1 entraram por emenda, depois de medir a qualidade do dado e de ver as taxas de topo, e **não são pré-registro** em sentido estrito (ver Emenda 3). As emendas ficam como foram gravadas, com data e hora.

## Texto original (escrito antes de qualquer resultado de B a E)

Registrado em 2026-11-18, antes de rodar análises. Qualquer mudança posterior entra como **emenda datada** no fim deste arquivo, com motivo, sem apagar o texto original.

## População

- **Base principal:** todos os eventos do CONS HOSPITALAR 2025 (27 UFs, `ANO_MES_EVENTO` 2025-01 a 2025-12), sem remoção de linhas. Se o perfil mostrar ID repetido no CONS, a análise usa o par (ID, arquivo) como unidade e a repetição é reportada; nada é deduplicado sem emenda.
- **Escopo comparável ao PDA 057 ("escopo painel"):** eventos com `LG_VALOR_PREESTABELECIDO = 0`. É a única exclusão da ficha que a base permite reproduzir (reembolso, rede própria, fornecimento direto e intermediária não são observáveis).

## Grupos de evento

- **Com glosa:** `VL_EVENTO_GLOSA > 0`.
- **Sem glosa:** `VL_EVENTO_GLOSA = 0`.
- **Glosa nula ou negativa:** grupo à parte, reportado, fora dos dois acima.
- Subdivisão obrigatória, porque a pergunta fala em "pagos": dentro de cada grupo, `VL_EVENTO_PAGO > 0` × `VL_EVENTO_PAGO = 0` (× negativo, se existir).
- "Pago sem glosa" do executivo = sem glosa **e** pago > 0. "Pago com glosa" = com glosa **e** pago > 0.

## Medidas

- **Volume:** número de eventos.
- **Ticket médio:** média de `VL_EVENTO_INFORMADO` por evento (principal) e média de `VL_EVENTO_PAGO` (secundário). **Mediana** das duas.
- **Taxa de glosa em valor:** Σ `VL_EVENTO_GLOSA` ÷ Σ `VL_EVENTO_INFORMADO` (ponderada por valor), no recorte.
- **Taxa de glosa em número:** eventos com glosa ÷ eventos totais, no recorte.
- **Recortes de B:** porte, modalidade (`NM_MODALIDADE`), UF do prestador, e total.

## Reconciliação (A)

- `informado − pago` **não é glosa**. A decomposição reporta: Σ informado, Σ pago, Σ glosa e o **resíduo** = informado − pago − glosa, por UF e mês, e a parte do resíduo atribuível a cada classe: (a) pago = 0 e glosa = 0; (b) valor preestabelecido; (c) eventos com item em pacote (`IND_PACOTE=1` no DET); (d) eventos com `VL_ITEM_PAGO_FORNECEDOR > 0`; (e) pago > informado; (f) restante. Classes podem se sobrepor: reporta-se em cascata, na ordem acima, cada evento na primeira classe que o pega.
- "Evento fechado" no sentido da ficha do PDA 057: pago + glosa ≥ informado − 1. Reportado como proporção, em valor e número.

## Curva ABC (C)

- **Chave do item:** (`CD_TABELA_REFERENCIA`, `CD_PROCEDIMENTO`). Código sozinho colide entre tabelas.
- **Critério 1 (exposição):** soma de `VL_ITEM_EVENTO_INFORMADO` por chave, separadamente para itens de eventos **com glosa** e itens de eventos **sem glosa**. Mede **onde está o valor cobrado** em eventos que sofreram alguma glosa, **não** mede a glosa do item. Todo item de um evento com glosa conta, mesmo que a glosa do evento seja ínfima. Sensibilidade: refazer com "evento com glosa ≥ 1% do informado".
- **Critério 2 (diferença no item):** por item com `VL_ITEM_EVENTO_PAGO > 0`, d = informado − pago do item. Reportam-se duas somas por chave: **líquida** (Σ d, inclui d negativo) e **só positiva** (Σ max(d,0)). Mede quanto o pago do item ficou abaixo do cobrado, **sem prova de que a diferença é glosa** (pode ser tabela, negociação, quantidade, pacote). Itens com pago = 0 ficam fora (podem ser não processados, pacote ou rateio).
  - Este critério só é interpretável se o teste de semântica do DET mostrar que informado e pago do item estão na mesma base (ambos totais). Se não estiverem, o critério 2 é reportado como **não interpretável**, com a evidência, por emenda.
- **Classes ABC:** ordena-se por valor decrescente; A = itens até 80% acumulado, B = 80% a 95%, C = resto. Reporta-se nº de chaves e % do valor em cada classe.
- **Tratamento à parte:** `IND_TABELA_PROPRIA = 1`, tabelas 90/98 (pacotes de operadora), `IND_PACOTE = 1` e eventos com `LG_VALOR_PREESTABELECIDO = 1`. Mostra-se a curva com e sem eles e quanto valor cada grupo representa.
- **Comparação entre critérios:** sobreposição das chaves classe A (nº e % do valor), e correlação de postos entre os dois rankings nas chaves comuns.
- Rótulo do procedimento: TUSS 22 versão 202609 (só nome; não entra em cálculo).

## Outliers (D), regra fixada antes de ver B

- Evento outlier se `VL_EVENTO_INFORMADO` > percentil 99,9 da distribuição nacional de 2025 (todos os eventos com informado > 0), **ou** `VL_EVENTO_INFORMADO ≤ 0`, **ou** `VL_EVENTO_GLOSA > VL_EVENTO_INFORMADO`, **ou** `VL_EVENTO_PAGO > 2 × VL_EVENTO_INFORMADO` (com informado > 0).
- B é refeita sem esses eventos e por semestre (2025-01..06 e 2025-07..12).

## Coerência externa (E)

- PDA 057, períodos 2025-01 e 2025-02, só operadoras de segmentação médico-hospitalar.
- O painel não tem denominador: compara-se a **mediana e a média simples entre operadoras** de % glosa inicial e % glosa final, por porte e modalidade, com a **taxa ponderada** do TISS no escopo painel (o TISS aberto não identifica operadora, então não há mediana entre operadoras do lado TISS). A diferença de unidade (ponderada × entre operadoras) é declarada como limite da comparação.
- `VL_EVENTO_GLOSA` é comparado com as duas (inicial e final) porque o dicionário não diz qual é.

## Contexto CNES (G, opcional)

- CNES 202609 (ST + LT). Hospital = `TP_UNIDADE` 05 (hospital geral) ou 07 (hospital especializado). Contagem e leitos por município (6 dígitos IBGE).
- Classes: 1, 2–3, 4–10, >10 hospitais, e "município omitido pela ANS" como classe própria.
- Resultado publicado só para classes; municípios com <4 hospitais nunca aparecem individualmente. Lista interna, não publicada.
- Defasagem CNES 202609 × eventos de 2025 é declarada.

## Dimensões clínicas (H, opcional)

- Taxa de glosa (valor e número) por caráter de atendimento, tipo de internação, capítulo do CID_1 (letra inicial agrupada em capítulos da CID-10) e modelo de remuneração do REM. No REM, cada evento é classificado como **modelo único** (código) ou **misto**; valores vêm do CONS, nunca somados depois do join.

## Regras gerais

- Toda cifra do relatório aponta para um CSV em `results/tables/` e o script que o gerou.
- Sem linguagem causal; sem estimativa nacional de perda; sem causa de glosa.
- Cobertura do TISS incompleta e variável por operadora: aviso junto de cada resultado nacional.

---

## Emenda 1 (2026-11-18 16:36:04): valores informados em escala inválida (antes de rodar B a E)

**Motivo (fato medido, `analysis/01_qualidade_escala.py`, tabelas `results/tables/q1`–`q7`):** 132.940 itens do DET com pago > 0 têm informado/pago na ordem de 10³; 84.284 deles exatamente 1000× (±0,1%). Exemplo no CSV oficial `SP_202509_HOSP_CONS.csv`: evento com informado 234058260 (sem decimais), pago 231235,31, glosa 233827024,69; no DET, itens com informado 69180 e pago 69,18. 23.902 eventos (0,30%) têm ao menos um item assim e somam R$ 438,9 bi dos R$ 593,5 bi informados e R$ 438,4 bi dos R$ 457,6 bi de glosa; 98,3% dos eventos do bloco de ID 74139xxxxx têm o sinal; concentração em Seguradora/Grande e set–nov/2025. **Inferência:** erro de escala no valor informado, presente no arquivo publicado. A origem (operadora ou ANS) não é determinável e não será investigada.

**Regras novas:**
- **R1 item em escala ×1000:** item com pago > 0 e informado/pago entre 999 e 1001.
- **R2 evento "valor informado não mensurável":** evento com ≥1 item R1. **Fica fora de numerador e denominador em B, C, D, E, G e H.** Não se corrige (dividir por 1000 não recupera a glosa, que nesses eventos é ≈ informado − pago). A análise A reporta os totais brutos ao lado dos segregados.
- **População principal de B–H:** todos os eventos exceto R2. Na curva ABC, os itens de eventos R2 ficam todos fora.
- **Sensibilidade obrigatória S1 (reportada junto ao principal, não só em D):** além de R2, excluir eventos com informado ≥ R$ 1.000.000. Motivo: restam 4.984 eventos ≥ R$ 1 mi sem o sinal R1, com R$ 46,7 bi informados e R$ 11,7 bi de glosa; parte é plausível (internações de 86–110 dias) e parte não (permanência de 1 dia, informado de R$ 8,7 mi e pago de R$ 1 mil; itens com razão ~10³ não exata; R$ 33,8 bi em itens com pago zero). A regra não usa a glosa. A taxa em valor muda de 12,4% (principal) para 6,9% (S1); a taxa em número de eventos quase não muda (42,1%).
- **Escopo painel (E):** principal + `LG_VALOR_PREESTABELECIDO=0` + **evento fechado** (pago + glosa ≥ informado − 1), que reproduz a definição de "guia fechada" da ficha do PDA 057.
- **Outliers (D):** o percentil 99,9 da regra original passa a ser calculado **depois** de retirar R2.
- **DET sem valor:** 2.618.714 linhas (528.344 eventos) têm informado e pago nulos; ficam fora das somas da ABC e são contadas à parte.
- **Fatos de coerência medidos (q7):** soma do informado do DET = informado do CONS em 99,2% dos eventos; soma do pago do DET = pago do CONS em 99,99996%; `VL_ITEM_PAGO_FORNECEDOR` **não** está somado ao `VL_ITEM_EVENTO_PAGO` (onde há fornecedor, pago do DET = pago do CONS em 100%; pago + fornecedor = pago do CONS em 0,2%). Logo os valores do item são totais e o critério 2 da ABC é interpretável.

---

## Emenda 2 (2026-11-18 16:46:28): item 5 acrescentado ao pedido (tipo de estabelecimento e natureza jurídica)

**Pedido:** tabular os mesmos valores (volume, ticket, taxa de glosa) por tipo de estabelecimento do prestador executante (classificação CNES) e por natureza jurídica, sem identificar o estabelecimento; se houver impedimento, indicar o fundamento.

**Fato:** o CONS/DET/REM não tem CNES, CNPJ, tipo de estabelecimento nem natureza jurídica do prestador (dicionário; `docs/dicionario.md`). A tabulação **no nível do prestador é impossível** com o dado aberto. O fundamento é pesquisado em fonte primária e registrado em `docs/fundamento.md` (declarado pela ANS × base legal possível não declarada).

**O que se faz (aproximação ecológica, rotulada como tal):** o evento é ligado ao **perfil CNES do município do prestador** (CNES ST 202609), não ao estabelecimento.
- Hospitais = `TP_UNID` 05 (geral) e 07 (especializado). Natureza jurídica pelo 1º dígito de `NAT_JUR`: 1 administração pública; 2 entidade empresarial; 3 sem fins lucrativos (4/5 se aparecerem: pessoa física/organização internacional).
- Perfil do município: (a) **tipo**, só gerais, só especializados, misto; (b) **natureza**, classe "predominante" se ≥ 2/3 dos hospitais do município forem de um grupo, senão "mista"; também a versão por leitos (`LEITHOSP`). (c) **contagem** 1, 2–3, 4–10, >10 hospitais (análise G).
- Eventos com município omitido pela ANS e municípios sem hospital 05/07 no CNES formam classes próprias.
- Regra de publicação: só classes agregadas; nenhuma linha por município; nenhuma classe com menos de 4 municípios **ou** com algum município de < 4 hospitais publicada isoladamente, municípios com < 4 hospitais entram apenas somados nas classes "1" e "2–3" da contagem e na classe agregada do perfil; lista de municípios em arquivo interno, fora deste repositório (não publicada).
- **Limite declarado:** a taxa de uma classe é a dos eventos ocorridos em municípios com aquele perfil, não a dos hospitais daquele tipo/natureza; o evento pode ter ocorrido em qualquer hospital do município (inclusive não hospital: o CONS só exige guia de resumo de internação). Defasagem CNES 202609 × eventos 2025.
- População principal e S1 como na Emenda 1.

---

## Emenda 3 (2026-11-18 17:19:17): leitura principal da taxa em valor (posterior aos resultados; declarada como tal)

**Transparência de tempo:** esta emenda é escrita **depois** de conhecer as taxas (q5, B, D) e a leitura adversarial (`docs/leitura-adversarial.md`, A1 e M3). A Emenda 1 também foi gravada ~1 minuto depois de `q5_cenarios_taxa_glosa.csv`, que já trazia 12,4% e 6,9%; portanto S1 **não** é pré-registro em sentido estrito: é regra de qualidade definida após medir o dado. O texto do relatório deve dizer isso.

**Fatos que motivam (CSV):** `D_limiares_informado.csv`: com corte do informado do evento entre R$ 250 mil e R$ 5 mi, a taxa em valor fica entre 6,65% e 7,19% (R$ 10 mi: 7,45%); sem corte, 12,37%. `D_eventos_ge1mi_glosa99.csv`: 564 eventos do principal com informado ≥ R$ 1 mi e glosa ≥ 99% somam 59,0% da glosa do principal; 97,2% no 2º semestre; 54,1% no bloco de ID 74139 (onde 98,3% dos eventos são R2). A ANS declarou no fórum do conjunto no dados.gov.br (05/08/2026, edição anterior à de 09/11) inconsistências em `VL_ITEM_EVENTO_INFORMADO` enviadas por algumas operadoras em 2025 e recomendou excluir outliers (fórum do conjunto "Procedimentos Hospitalares por UF" no dados.gov.br, https://dados.gov.br/dados/conjuntos-dados/procedimentos-hospitalares-por-uf).

**Regra de leitura (não muda nenhum cálculo):**
- A taxa de glosa em valor é apresentada como **faixa de sensibilidade a cortes de valor extremo**: 6,7% a 7,2% (cortes de R$ 250 mil a R$ 5 mi), com S1 (R$ 1 mi; 6,9%) como ponto de referência das tabelas. O valor sem corte (12,4%) é sempre mostrado ao lado, com a explicação de que 59% da sua glosa vem de 564 eventos com perfil compatível com o erro de escala (inferência).
- Não se exclui por glosa ≥ 99% (seleção pelo desfecho); o número só descreve o peso desses eventos.
- A taxa em número de eventos (42,1%) é estável entre principal e S1, mas não "em qualquer corte" (bruto 42,3%; escopo painel 46,9%; glosa ≥ 1% do informado 30,6%).
- Resultados em valor de recortes pequenos (UF, classes de G) indicam quantos eventos ≥ R$ 1 mi existem no recorte quando o par principal/S1 diverge.

**Desvios registrados sem emenda anterior (B6):** leitos de G vêm de `QT_EXIST` do CNES LT 202609, não de `LEITHOSP` (indicador 0/1 no ST); a dimensão "regime de internação" foi acrescentada a H. Critério "glosa ≥ 1%": D conta eventos com informado ≤ 0 e glosa > 0 como ≥ 1% (118 eventos a mais que C).

> Correção à Emenda 3 (2026-11-18 17:21:34): o limite inferior arredondado a uma casa é **6,6%** (6,647% em `D_limiares_informado.csv`), não 6,7%. A faixa correta é 6,6% a 7,2%.
