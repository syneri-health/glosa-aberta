# Glosa em internações hospitalares no TISS aberto da ANS (2025)

Estudo descritivo e reprodutível. Base: TISS aberto da ANS, segmento HOSPITALAR, eventos de janeiro a dezembro de 2025, arquivos republicados em 09/11/2026 (972 arquivos; 8.004.199 eventos de internação). Coleta e análise em 18/11/2026.

**Aviso geral, válido para todo número nacional deste documento.** A cobertura do TISS aberto é incompleta e varia por operadora (depende do envio de cada operadora e não é observável na base). Nenhum número aqui é estimativa nacional de glosa, de perda ou de desempenho de operadora, hospital ou produto.

## Como ler os números

| Termo | Significado |
|---|---|
| Evento | Internação (guia de resumo de internação e guias a ela unidas). A glosa é medida no evento, não no procedimento nem no item. |
| Bruto | Os 8.004.199 eventos, sem remoção. |
| R2 | 23.902 eventos com ao menos um item cujo valor informado é cerca de 1.000 vezes o pago (erro de escala no informado publicado). Ficam fora de numerador e denominador em B a H. Regra definida pela Emenda 1 de `docs/definicoes.md` depois de medir a qualidade do dado (ver nota abaixo). |
| Principal | Bruto menos R2: 7.980.297 eventos. É a população das respostas. |
| S1 | Principal menos eventos com valor informado de R$ 1 milhão ou mais: 7.975.313 eventos. É a referência de sensibilidade, mostrada ao lado do principal em todo resultado em valor. Não é um piso: ver achado 3. |
| Taxa em valor | Soma da glosa dividida pela soma do informado. |
| Taxa em número | Eventos com glosa (glosa maior que zero) dividido pelo total de eventos. |
| Pago sem glosa | Evento com glosa igual a zero e pago maior que zero. |
| Pago com glosa | Evento com glosa maior que zero e pago maior que zero. |

**Nota de método sobre R2 e S1.** Nem R2 nem S1 são pré-registro em sentido estrito. A Emenda 1 foi gravada cerca de um minuto depois de a tabela `q5_cenarios_taxa_glosa.csv` já mostrar 12,4%, 6,9% e 42,1%, e a Emenda 3 foi escrita depois de conhecer as taxas e a leitura adversarial. São regras de qualidade definidas após medir o dado. A mitigação é a estabilidade da taxa entre limiares de corte diferentes (achado 3, `D_limiares_informado.csv`).

Tipos de afirmação: **Fato** é o que foi medido e está em tabela; **Inferência** é leitura que decorre do fato com raciocínio explícito; **Hipótese** é explicação possível que a base não permite testar.

---

## Cinco achados para a gestão

### Achado 1. Os eventos pagos com glosa têm valor informado e valor pago maiores do que os pagos sem glosa

**Número.** No período de janeiro a dezembro de 2025, na população principal (7.980.297 eventos de internação):

- Pago sem glosa: 3.763.396 eventos (47,2%). Valor informado médio de R$ 13.201,88 (mediana R$ 4.396,39); valor pago médio de R$ 8.942,94 (mediana R$ 3.843,87).
- Pago com glosa: 3.082.585 eventos (38,6%). Valor informado médio de R$ 26.452,82 (mediana R$ 8.620,04); valor pago médio de R$ 17.861,44 (mediana R$ 7.207,71).
- Em S1: pago sem glosa, 3.761.972 eventos, informado médio R$ 9.603,03 (mediana R$ 4.393,40); pago com glosa, 3.080.171 eventos, informado médio R$ 20.026,22 (mediana R$ 8.610,13). A média muda com o corte; a mediana quase não muda.
- Fora dos dois grupos: 854.408 eventos (10,7%) sem glosa e com pago zero, e 279.908 eventos com glosa e pago zero.

**O que não se pode concluir.** Que o evento maior tenha mais glosa por ser maior (evento maior reúne mais itens e mais chance de qualquer glosa); qual foi o motivo da glosa; que o pago seja o informado menos a glosa (na população principal a glosa corresponde a 29,0% da diferença entre informado e pago; ver seção A); que "procedimento" e "evento" sejam a mesma coisa, pois a base mede internações.

Referência: `results/tables/B_resumo_executivo.csv`, `B_grupos_glosa_pago.csv`; `analysis/11_B_glosa_eventos.py`. Figura: `results/figures/f2_pago_com_sem_glosa.png`.

*Aviso: cobertura do TISS incompleta e variável por operadora; não é estimativa nacional.*

### Achado 2. Quatro em cada dez eventos têm alguma glosa, mas a glosa típica é pequena

**Número.** Na população principal, 3.362.493 de 7.980.297 eventos (42,1%) têm alguma glosa; em S1, 3.360.014 de 7.975.313 (42,1%). Entre os eventos com glosa e informado positivo, a mediana do percentual glosado é 4,7% do informado do evento; o percentil 75 é 17,7%; o percentil 90 é 51,6%.

- 916.719 eventos (27,3% dos eventos com glosa) têm glosa abaixo de 1% do informado e somam 0,3% do valor glosado.
- 202.035 eventos (6,0% dos eventos com glosa) têm glosa de 99% ou mais do informado. Eles somam 64,1% do valor glosado no principal e 13,1% em S1. A concentração no principal não é uma característica geral da glosa: depende de eventos de valor extremo (achado 3).
- Exigir glosa de pelo menos 1% do informado reduz a taxa em número de 42,1% para 30,6% (2.445.774 eventos em `D_taxas_por_cenario.csv`; `C_02b_sensibilidade_ge1pct.csv` conta 2.445.656, porque trata de outro modo 118 eventos com informado menor ou igual a zero e glosa positiva) e quase não altera a taxa em valor (12,4% para 12,3%).

**O que não se pode concluir.** Que uma glosa de poucos reais seja irrelevante para o hospital (a base só tem o valor do evento); que o corte de 1% seja o certo (é uma escolha de sensibilidade, não de definição); que glosas de 99% ou mais sejam recusas totais de cobrança legítima (podem ser evento não processado, erro de preenchimento ou item em escala inválida não detectada).

Referência: `B_taxas_glosa.csv`, `B_pct_glosado_quantis.csv`, `B_pct_glosado_faixas.csv`, `D_taxas_por_cenario.csv` (cenários `principal_crit1pct`); `analysis/11_B_glosa_eventos.py`, `analysis/12_D_sensibilidade.py`.

*Aviso: cobertura do TISS incompleta e variável por operadora; não é estimativa nacional.*

### Achado 3. A taxa de glosa em valor é de 6,6% a 7,2% quando se cortam eventos de valor extremo, e de 12,4% sem corte; em número, é 42,1%

**Número.** Nos 8.004.199 eventos brutos, a glosa soma R$ 457,6 bi sobre R$ 593,5 bi informados (taxa de 77,1%). Dessa glosa, R$ 438,4 bi vêm de 23.902 eventos (0,3% dos eventos) com item em escala inválida (R2), que somam R$ 438,9 bi de informado. Retirados os R2, a taxa em valor é 12,4% (população principal, sem corte de valor).

**Faixa de sensibilidade a cortes de valor extremo.** Excluindo eventos com informado acima de um limiar, a taxa em valor do principal fica em 6,6% (limiar de R$ 250 mil), 6,8% (R$ 500 mil), 6,9% (R$ 1 mi, S1, referência das tabelas), 7,0% (R$ 2 mi) e 7,2% (R$ 5 mi); com R$ 10 mi sobe a 7,4% (`D_limiares_informado.csv`). Aplicando a regra de outliers de D (corte no percentil 99,9, R$ 588.603,95, e demais critérios), a taxa é 6,8%. A faixa é, portanto, **6,6% a 7,2% para limiares entre R$ 250 mil e R$ 5 mi**, e S1 não é piso: no primeiro semestre, S1 (7,7%) fica acima do principal (6,6%).

**Por que o 12,4% fica ao lado, e não no lugar.** 564 eventos do principal têm informado de R$ 1 mi ou mais e glosa de 99% ou mais do informado. Somam R$ 11,29 bi de glosa, ou 59,0% da glosa do principal (`D_eventos_ge1mi_glosa99.csv`). Perfil: 97,2% estão no segundo semestre (set, out e nov: 69, 200 e 184 eventos); 54,1% estão no bloco de ID 74139xxxxx, onde 98,3% dos eventos são R2; 491 são de Seguradora de porte grande e 70 de Medicina de Grupo de porte grande. **Inferência:** o perfil é compatível com o mesmo erro de escala dos R2 (mesma concentração de modalidade, de porte, de meses e de bloco de ID), com razão de item fora da janela de 999 a 1.001. Não está provado. Esses eventos não foram excluídos pela glosa (seleção pelo desfecho); o número só descreve o peso deles.

**Declaração da ANS (sobre a edição anterior).** No fórum do conjunto hospitalar no dados.gov.br, em 05/08/2026, a ANS declarou ter identificado inconsistências em parte das informações financeiras enviadas por algumas operadoras relativas a 2025, "como os observados na variável VL_ITEM_EVENTO_INFORMADO", e sugeriu aplicar filtros para excluir valores fora do padrão (fórum do conjunto "Procedimentos Hospitalares por UF" no dados.gov.br, https://dados.gov.br/dados/conjuntos-dados/procedimentos-hospitalares-por-uf). A resposta trata da liberação de 18/06/2026, não da de 09/11/2026 usada aqui. **Inferência:** o padrão relatado (medicina de grupo e seguradora, outubro e novembro) coincide com o medido. A origem de cada evento, porém, não é determinável com esta base.

**Sobre S1.** S1 e o corte de R$ 1 mi foram definidos depois de medir a qualidade do dado e de ver as taxas (Emendas 1 e 3), não são pré-registro. A mitigação é que a taxa varia pouco entre limiares de R$ 250 mil a R$ 5 mi.

**Taxa em número.** É 42,1% no principal e em S1. Não é estável em todos os cortes: 42,3% no bruto, 46,9% no escopo painel, 30,6% com glosa de pelo menos 1% do informado, 43,2% e 41,1% nos dois semestres (`q5_cenarios_taxa_glosa.csv`, `D_taxas_por_cenario.csv`).

**O que não se pode concluir.** Qual é a taxa verdadeira; que o erro de escala seja da operadora ou da ANS na origem; que 6,6% a 7,2% seja a taxa correta (o corte por valor retira também eventos plausíveis, como internações longas, e a faixa só mostra a sensibilidade a esse corte); que a taxa em número seja imune a erro. A taxa de 16,8% do "escopo painel" (apenas eventos fechados e sem valor preestabelecido) não é comparável à principal sem essa ressalva.

Referência: `q5_cenarios_taxa_glosa.csv`, `q2_classes_escala.csv`, `q6_grandes_sem_sinal.csv`, `A_reconciliacao_total.csv`, `D_taxas_por_cenario.csv`, `D_limiares_informado.csv`, `D_eventos_ge1mi_glosa99.csv`; `analysis/01_qualidade_escala.py`, `analysis/10_A_reconciliacao.py`, `analysis/12_D_sensibilidade.py`. Figura: `results/figures/f1_qualidade_escala.png`.

*Aviso: cobertura do TISS incompleta e variável por operadora; não é estimativa nacional.*

### Achado 4. A curva ABC mostra onde está o valor cobrado, não onde está a glosa; o topo é de grupos consolidados, tabela própria e pacotes

**Número.** Nos itens de eventos com glosa (população principal), a soma do valor informado dos itens é R$ 84,5 bi, em 36.919 chaves (tabela e código). Quatro chaves reúnem 61,0%: grupo 031 da tabela 63 (diárias, taxas e gases medicinais), 30,7%; grupo 029 (materiais e OPME), 15,0%; tabela própria da operadora, 7,7%; grupo 030 (medicamentos), 7,6%. A tabela 63 inteira (31 chaves) responde por 54,5% do valor (54,5% em S1), a tabela 98 (pacotes de operadora) por 21,2% (16,1% em S1) e a tabela própria (00) por 7,7% (9,5% em S1). Os primeiros procedimentos identificáveis (TUSS 22) aparecem a partir do 6º posto: visita hospitalar a paciente internado (R$ 1,03 bi, 1,2%). Sem tabela própria, pacotes, valor preestabelecido e tabela 63, restam R$ 14,0 bi, e a classe A passa a ter 406 chaves. Nos eventos sem glosa, as quatro primeiras chaves somam 37,9% do valor, com as mesmas chaves no topo; a composição por tabela, porém, muda com S1 (tabela 98: 50,6% no principal e 21,8% em S1; tabela 63: 32,6% e 51,7%; `C_06_por_tabela.csv`, `B_peso_tabela98_s1.csv`).

**O que não se pode concluir.** Que o item tenha sido glosado (o DET não traz glosa por item; todo item de evento com glosa conta, mesmo que a glosa do evento seja ínfima); que as chaves do topo sejam as que mais geram glosa; que a tabela 63 diga qual procedimento foi feito (é grupo agregado); que o critério 2 (diferença entre informado e pago do item) seja glosa. Cada comparação entre "glosados" e "não glosados" é de exposição, não de risco.

Referência: `C_01_classes.csv`, `C_02_top50.csv`, `C_03_tratamento_peso.csv`, `C_04_tratamento_efeito.csv`, `C_04b_top10_entram_saem.csv`, `C_06_por_tabela.csv`, `C_07a_S1_resumo.csv`; `analysis/20_C_abc.py`, `analysis/21_C_rotulos.py`. Figura: `results/figures/f4_abc_criterio1.png`.

*Aviso: cobertura do TISS incompleta e variável por operadora; não é estimativa nacional.*

### Achado 5. O dado aberto não permite tabular por tipo de estabelecimento nem por natureza jurídica do prestador; o fundamento não é declarado pela ANS

**Número.** O TISS aberto não tem CNES, CNPJ, tipo de estabelecimento nem natureza jurídica do prestador (só município e UF; o município é omitido em 3.158 eventos da população principal). A tabulação no nível do prestador é, portanto, impossível. **Fundamento, declarado pela ANS:** a regra de omissão do município (dicionário) e a premissa geral de reduzir o risco de reidentificação por cruzamento nos dados abertos. Nenhum documento consultado declara o motivo da omissão de prestador, de tipo de estabelecimento ou de natureza jurídica. **Base legal possível, não declarada para este conjunto:** o Decreto 7.724/2012, art. 5º, § 2º, poderia sustentar sigilo concorrencial (informação cuja divulgação represente vantagem competitiva), mas a ANS não o invocou; o inventário do PDA 2026-2028 marca a base bruta do TISS como "possui conteúdo sigiloso = SIM" (sem dizer quais campos nem por quê). Não foi identificada vedação legal específica para tipo de estabelecimento ou natureza jurídica: pessoa jurídica não é dado pessoal na LGPD. **Inferência, a confirmar com a ANS:** é uma escolha de desenho e de risco, pois a própria ANS publica CNES, CNPJ e nome do estabelecimento em outros conjuntos.

**Resultado secundário e fraco: aproximação ecológica.** Ligou-se cada evento ao perfil CNES do município do prestador (CNES 202609, hospitais de tipo 05 e 07). Taxa de glosa em valor por natureza predominante dos hospitais do município (principal / S1; eventos; municípios): empresarial 15,0% / 7,4% (937.353; 60); sem fins lucrativos 4,7% / 4,7% (114.542; 20); pública 24,2% / 7,3% (22.603; 12); mista 12,3% / 7,0% (6.193.757; 171); agregado de municípios com menos de 4 hospitais 8,9% / 5,7% (706.930; 1.182). A classe pública cai de 24,2% para 7,3% com a saída de 7 eventos de R$ 1 mi ou mais; a sem fins lucrativos tem 8 desses eventos. Pela versão ponderada por leitos, a classe sem fins lucrativos tem 44 municípios e 419.079 eventos, e a margem em S1 sobre o agregado é de 5,4% contra 5,7%, sem teste estatístico.

**O que não se pode concluir.** Qualquer coisa sobre hospitais públicos, empresariais ou filantrópicos: a taxa é a dos eventos ocorridos em municípios com aquele perfil, e o evento pode ter ocorrido em qualquer estabelecimento do município; o CNES é de setembro de 2026 e os eventos são de 2025; as classes são pequenas e a leitura é frágil; nenhum estabelecimento é identificado.

Referência: `G_perfil_natureza.csv`, `G_perfil_natureza_leitos.csv`, `G_perfil_tipo.csv`, `G_cobertura_ligacao.csv`, `G_contagem_classes.csv`; `analysis/14_G_item5_cnes.py`; fundamento em `docs/fundamento.md`.

*Aviso: cobertura do TISS incompleta e variável por operadora; não é estimativa nacional.*

**Nota sobre a comparação com o PDA 057.** Ficou no corpo (seção E), não entre os cinco achados, por duas razões: compara unidades diferentes (taxa ponderada em valor do TISS contra mediana e média entre operadoras do painel, que não tem denominador) e, no segundo semestre, o resultado depende de eventos de R$ 1 mi ou mais fora de R2 (inferência: do mesmo perfil dos 564 eventos do achado 3). É uma checagem de coerência, não um resultado para decisão.

---

## Respostas ao pedido

**Leitura do pedido.** Os itens 1 a 4 foram lidos assim: (1) volume e (2) ticket médio dos pagos sem glosa e dos pagos com glosa; (3) curva ABC de procedimentos glosados; (4) curva ABC de procedimentos não glosados; (5) a tabulação dos mesmos valores por tipo de estabelecimento e natureza jurídica. A base mede **eventos de internação**; o procedimento só existe no DET, sem glosa por item. Por isso 1 e 2 estão em eventos, e 3 e 4 em itens de eventos com e sem glosa.

### Itens 1 e 2. Volume e ticket médio, pagos sem glosa e com glosa

Valores em R$. Principal e S1 lado a lado. Fonte: `B_resumo_executivo.csv`; script `analysis/11_B_glosa_eventos.py`.

| Grupo | População | Eventos | % dos eventos | Informado médio | Informado mediana | Pago médio | Pago mediana |
|---|---|---:|---:|---:|---:|---:|---:|
| Pago sem glosa | Principal | 3.763.396 | 47,2% | 13.201,88 | 4.396,39 | 8.942,94 | 3.843,87 |
| Pago sem glosa | S1 | 3.761.972 | 47,2% | 9.603,03 | 4.393,40 | 8.892,89 | 3.844,31 |
| Pago com glosa | Principal | 3.082.585 | 38,6% | 26.452,82 | 8.620,04 | 17.861,44 | 7.207,71 |
| Pago com glosa | S1 | 3.080.171 | 38,6% | 20.026,22 | 8.610,13 | 17.318,55 | 7.202,85 |
| Todos os eventos | Principal | 7.980.297 | 100,0% | 19.375,49 | 5.620,67 | 11.116,78 | 3.939,88 |
| Todos os eventos | S1 | 7.975.313 | 100,0% | 13.531,19 | 5.615,21 | 10.883,45 | 3.939,52 |

Fora dos dois grupos (`B_grupos_glosa_pago.csv`, total, principal): sem glosa e pago zero, 854.408 eventos (informado médio R$ 24.070,13); com glosa e pago zero, 279.908 eventos (informado médio R$ 10.108,69).

Glosa no grupo com glosa (principal): soma de R$ 19,1 bi nos 3.362.493 eventos com glosa, ou R$ 5.689,91 por evento glosado em média; no grupo pago com glosa, R$ 18,1 bi (R$ 5.867,42 por evento). Em S1: R$ 7,5 bi e R$ 2.221,85 por evento glosado.

Volume em itens (DET, população principal, `C_00_populacao.csv`): 36.513.486 itens em eventos com glosa e 28.557.737 itens em eventos sem glosa. A base não diz quais desses itens foram glosados.

Por porte e modalidade da operadora, taxa em número e em valor (principal / S1), `B_taxas_glosa.csv`:

| Recorte | Taxa em número | Taxa em valor (principal) | Taxa em valor (S1) |
|---|---:|---:|---:|
| Autogestão | 51,6% | 9,0% | 8,9% |
| Cooperativa Médica | 42,7% | 5,0% | 4,9% |
| Filantropia | 18,5% | 2,3% | 2,3% |
| Medicina de Grupo | 36,6% | 10,9% | 8,7% |
| Seguradora Especializada em Saúde | 49,6% | 18,2% | 6,0% |
| Porte grande | 44,1% | 13,3% | 7,2% |
| Porte médio | 35,6% | 5,8% | 5,5% |
| Porte pequeno | 32,7% | 5,8% | 5,8% |
| Sem beneficiários | 20,3% | 4,7% | 4,7% |

Por UF do prestador, a taxa em valor vai de 5,4% (CE) a 46,7% (RR) no principal, e de 4,6% (PI) a 13,3% (RR) em S1 (`B_taxas_glosa.csv`). Os extremos do principal são movidos por poucos eventos (`D_taxa_por_uf_principal_s1.csv`): em RR, 1 evento de R$ 1 mi ou mais responde por 82,5% da glosa da UF (46,7% cai para 13,3% em S1); em TO, 9 eventos de R$ 1 mi ou mais, e o maior deles responde por 64,1% da glosa da UF (17,2% cai para 7,1%). Figura: `results/figures/f3_taxa_porte_modalidade.png`.

**Limites.** Porte e modalidade são agrupamentos de operadoras, não operadoras; os números não ranqueiam desempenho. Eventos com pago zero e sem glosa podem ser eventos não pagos, rede própria ou valor preestabelecido (hipótese; a base não distingue). Em S1 esse grupo tem 853.327 eventos, R$ 7,9 bi de informado e informado médio de R$ 9.306,27, contra R$ 20,6 bi e R$ 24.070,13 no principal (`D_pago0_glosa0_s1.csv`).

*Aviso: cobertura do TISS incompleta e variável por operadora; não é estimativa nacional.*

### Itens 3 e 4. Curva ABC de itens de eventos glosados e não glosados

Chave do item: tabela de referência mais código do procedimento. **Critério 1 (exposição):** soma do valor informado dos itens, separadamente para eventos com glosa (item 3) e sem glosa (item 4). Classes: A até 80% do valor acumulado; B de 80% a 95%; C o restante. Fonte: `C_01_classes.csv`, `C_04_tratamento_efeito.csv`, `C_07a_S1_resumo.csv`; scripts `analysis/20_C_abc.py`, `analysis/21_C_rotulos.py`.

| Curva | População | Valor (R$) | Chaves | Classe A | Classe B | Classe C |
|---|---|---:|---:|---:|---:|---:|
| Eventos com glosa | Principal | 84,5 bi | 36.919 | 125 chaves | 988 | 35.806 |
| Eventos com glosa | S1 | 64,0 bi | 36.848 | 86 chaves | 1.182 | 35.580 |
| Eventos sem glosa | Principal | 70,3 bi | 37.696 | 165 chaves | 906 | 36.625 |
| Eventos sem glosa | S1 | 44,1 bi | 37.668 | 103 chaves | 1.512 | 36.053 |

Maiores chaves nos eventos com glosa, população principal (`C_02_top50.csv`):

| Posto | Tabela e código | Rótulo | Valor (R$) | % do valor |
|---:|---|---|---:|---:|
| 1 | 63 / 031 | Diárias, taxas e gases medicinais (grupo) | 25,96 bi | 30,7% |
| 2 | 63 / 029 | Materiais e OPME (grupo) | 12,64 bi | 15,0% |
| 3 | 00 / tabela própria | Código criado pela operadora | 6,53 bi | 7,7% |
| 4 | 63 / 030 | Medicamentos (grupo) | 6,45 bi | 7,6% |
| 5 | 98 / 64618366 | Pacote de operadora | 1,47 bi | 1,7% |
| 6 | 22 / 10102019 | Visita hospitalar (paciente internado) | 1,03 bi | 1,2% |
| 7 | 22 / 10104020 | Atendimento do intensivista em UTI (plantão de 12 horas) | 731,2 mi | 0,9% |
| 8 | 98 / 64150330 | Pacote de operadora | 634,1 mi | 0,8% |
| 9 | 22 / 31309054 | Cesariana | 361,2 mi | 0,4% |
| 10 | 98 / 84561866 | Pacote de operadora | 265,7 mi | 0,3% |

Maiores chaves nos eventos sem glosa, população principal (`C_02_top50.csv`): 63/031, R$ 14,91 bi (21,2%); 63/029, R$ 4,35 bi (6,2%); tabela própria, R$ 4,24 bi (6,0%); 63/030, R$ 3,11 bi (4,4%); depois pacotes da tabela 98 (R$ 1,04 bi, 1,5%, e menos). As quatro primeiras somam 37,9% do valor.

Peso do que não identifica procedimento (`C_03_tratamento_peso.csv`, `C_06_por_tabela.csv`, valor informado nos eventos com glosa; principal / S1): tabela 63, 54,5% / 54,5%; tabela 98 (pacotes), 21,2% / 16,1%; tabela própria (00), 7,7% / 9,5%; TUSS 22 (procedimentos), 14,8% / 17,6%; TUSS 20 (medicamentos), 1,7% / 2,1%; TUSS 19 (materiais e OPME), 0,2% / 0,2%. Qualquer um dos quatro tratamentos (tabela própria, tabelas 90 e 98, pacote, valor preestabelecido) cobre 29,1% do valor no principal e 25,9% em S1. Nos eventos sem glosa, a tabela 98 vai de 50,6% (principal) a 21,8% (S1) e a tabela 63, de 32,6% a 51,7%.

Sem esses tratamentos, a curva muda: com a exclusão de tabela própria, pacotes e valor preestabelecido, a classe A tem 10 chaves; retirando também a tabela 63, restam R$ 14,0 bi em 13.904 chaves e a classe A passa a ter 406 chaves (`C_04_tratamento_efeito.csv`). Os maiores procedimentos identificáveis desse recorte (`C_04b_top10_entram_saem.csv`): visita hospitalar (R$ 1,03 bi), atendimento do intensivista em UTI (R$ 729,3 mi), cesariana (R$ 360,7 mi), ureterorrenolitotripsia flexível a laser (R$ 196,9 mi) e denervação percutânea de faceta articular (R$ 190,9 mi).

**Critério 2 (diferença no item), como contraprova.** Para itens com pago maior que zero, a soma positiva de informado menos pago é R$ 18,7 bi em 43.176 chaves; a classe A tem 4 chaves (78,5% do valor), as mesmas quatro do topo do critério 1 (63/031, 50,2%; 63/029, 14,2%; tabela própria, 7,3%; 63/030, 6,8%). O DET tem informado e pago do item no mesmo nível (totais), então o critério é interpretável, mas a diferença pode ser tabela, negociação, quantidade ou pacote, e não prova glosa.

**Limites.** O DET não tem glosa por item: não existe curva ABC "do que foi glosado". As duas curvas se parecem porque o valor cobrado se concentra nas mesmas chaves: 82 chaves são classe A nas duas (de 125 e 165) e a correlação de postos nas chaves comuns é 0,82 (`C_05a_sobreposicao_A.csv`, `C_05b_spearman.csv`). Em S1, o topo muda pouco (as mesmas 4 chaves lideram), mas a classe A do critério 2 passa de 4 para 65 chaves (`C_07a_S1_resumo.csv`). Inferência: o corte retira eventos com valor muito concentrado na tabela 63 (R$ 11,3 bi de informado de itens dessa tabela estão nos eventos excluídos, `C_07c_S1_excluidos_por_tabela.csv`). Figura: `results/figures/f4_abc_criterio1.png`.

*Aviso: cobertura do TISS incompleta e variável por operadora; não é estimativa nacional.*

### Item 5. Tipo de estabelecimento (CNES) e natureza jurídica

**Resposta curta.** No nível do prestador, não é possível: o CONS, o DET e o REM não têm CNES, CNPJ, tipo de estabelecimento nem natureza jurídica. O dicionário só traz município e UF do prestador, e omite o município quando houve um único prestador hospitalar nele no ano (3.158 eventos).

**Fundamento (detalhe em `docs/fundamento.md`).**

- *Declarado pela ANS:* a regra de omissão do município (dicionário); que os dados abertos são tratados para reduzir o risco de reidentificação por cruzamento (Plano de Dados Abertos 2021-2023); que a LGPD motivou "adaptações" no conjunto TISS (notícia da ANS, sem listar campos). Nenhum documento consultado declara o fundamento da omissão de prestador, de operadora, de tipo de estabelecimento ou de natureza jurídica.
- *Base legal possível, não declarada pela ANS para este conjunto:* LGPD, art. 12 (reidentificação de beneficiário em célula pequena); Decreto 7.724/2012, art. 5º, § 2º (informação cuja divulgação represente vantagem competitiva; é o dispositivo que melhor sustentaria sigilo concorrencial, mas a ANS não o invocou) e art. 6º, I (sigilos previstos em lei); o inventário do PDA 2026-2028 marca a base bruta do TISS como "conteúdo sigiloso = SIM", sem detalhar campos. Sem vedação legal específica identificada para tipo de estabelecimento ou natureza jurídica: pessoa jurídica não é dado pessoal (LGPD, art. 5º, I), e a RN 501/2022 (art. 21; lida em reprodução secundária, não no site da ANS) obriga as operadoras a proteger dados assistenciais individualizáveis, sem restringir dado de prestador.
- *Escolha de desenho (inferência, a confirmar com a ANS):* a própria ANS publica CNES, CNPJ, nome do estabelecimento e operadora em outros conjuntos (Produtos e Prestadores Hospitalares, PDA 037). Não há chave comum com o TISS aberto, então esses conjuntos não recuperam o prestador de cada evento.
- *Caminho:* pedido de campo novo por `dadosabertos@ans.gov.br` ou na consulta pública prevista no PDA 2026-2028 (cronograma de abertura de bases; a meta de 31/05/2027 é a de publicação da base "Dados Consolidados do TISS", não da consulta); pedido de acesso pela LAI (art. 10), com risco de negativa pelo Decreto 7.724, art. 13, III, e art. 5º, § 2º.
- *Não verificado ou lido só em parte:* o PDA 2026-2028 completo (PDF só imagem), Fala.BR, QUALISS, qualquer parecer de LGPD do TISS aberto, o Plano 2024-2026 e o Relatório de Monitoramento 2024-2026, a Lei 6.404 (não consultada) e as Leis 9.656 e 9.961 (só trechos).

**Aproximação ecológica (rótulo obrigatório: perfil do município, não do hospital).** Cada evento da população principal foi ligado ao perfil CNES 202609 do município do prestador (hospital = tipo 05 ou 07; natureza pelo 1º dígito da natureza jurídica). Cobertura da ligação (`G_cobertura_ligacao.csv`): 7.975.185 eventos em 1.445 municípios com hospital no CNES; 3.158 eventos com município omitido pela ANS; 1.954 eventos em 154 municípios sem hospital no CNES. Só classes agregadas; nenhum município ou estabelecimento é identificado.

Por natureza predominante dos hospitais do município (≥ 2/3 dos hospitais), fonte `G_perfil_natureza.csv`. Informado médio: principal / S1. A contagem de eventos pago sem glosa e com glosa é a do principal.

| Classe | Municípios | Eventos | Taxa valor (principal / S1) | Taxa número | Pago sem glosa: eventos; informado médio (R$) | Pago com glosa: eventos; informado médio (R$) |
|---|---:|---:|---|---:|---|---|
| Predominante empresarial | 60 | 937.353 | 15,0% / 7,4% | 47,3% | 444.489; 8.351,49 / 6.969,07 | 419.085; 18.570,08 / 14.423,11 |
| Predominante sem fins lucrativos | 20 | 114.542 | 4,7% / 4,7% | 46,7% | 56.487; 9.071,35 / 9.071,35 | 51.915; 15.822,39 / 15.610,69 |
| Predominante pública | 12 | 22.603 | 24,2% / 7,3% | 49,2% | 8.508; 9.799,81 / 9.799,81 | 10.514; 26.112,12 / 17.922,64 |
| Mista | 171 | 6.193.757 | 12,3% / 7,0% | 40,9% | 2.926.257; 14.762,91 / 10.346,61 | 2.306.591; 30.151,76 / 22.449,14 |
| Agregado (menos de 4 hospitais ou perfil raro) | 1.182 | 706.930 | 8,9% / 5,7% | 45,2% | 324.783; 6.635,02 / 6.618,29 | 292.554; 10.553,46 / 9.853,48 |

Por tipo de hospital do município (`G_perfil_tipo.csv`): só hospitais gerais, 92 municípios, 554.806 eventos, taxa em valor 13,0% / 6,0%, em número 39,4%; tipos misto, 171 municípios, 6.713.449 eventos, 12,5% / 7,0%, 42,0%. A classe "só especializados" não tem município com 4 ou mais hospitais; nada foi fundido. O agregado (8,9% / 5,7%) é idêntico nas três tabelas de perfil e é a soma das classes 1 e 2 a 3 da contagem de hospitais (832 e 350 municípios; 160.835 e 546.095 eventos).

Por número de hospitais no município (`G_contagem_classes.csv`), taxa em valor principal / S1: 1 hospital (832 municípios), 7,5% / 6,3%; 2 a 3 (350), 9,1% / 5,5%; 4 a 10 (204), 12,0% / 5,9%; mais de 10 (59), 12,6% / 7,2%. Com a natureza ponderada por leitos (`G_perfil_natureza_leitos.csv`), predominante sem fins lucrativos é 6,8% / 5,4% e predominante pública, 21,7% / 6,5%.

**Leitura.** *Fato:* a classe de municípios com predominância de hospitais sem fins lucrativos tem a menor taxa em valor no principal (4,7%) e em S1 (4,7%, contra 5,7% a 7,4% nas demais); a diferença não existe na taxa em número (46,7% contra 40,9% a 49,2%). A classe pública vai de 24,2% a 7,3% com a saída de 7 eventos de R$ 1 mi ou mais (`n_eventos_ge1mi` em `G_perfil_natureza.csv`); as colunas `n_eventos_ge1mi` dos `G_*` mostram quantos eventos desse tamanho há em cada classe (empresarial, 298; mista, 4.622; agregado, 49). *Inferência:* a ordem entre as classes depende do tratamento do valor informado; só a posição baixa da classe sem fins lucrativos resiste a S1 (com leitos, 5,4% contra 5,7% do agregado, margem de 0,3 ponto percentual sem teste). *Hipótese, sem teste possível:* o resultado reflete a mistura de operadoras e de serviços em cada município, e não o tipo de hospital. Nada disso autoriza dizer que hospitais filantrópicos sofrem menos glosa.

*Aviso: cobertura do TISS incompleta e variável por operadora; não é estimativa nacional.*

---

## Análises

### A. Reconciliação entre informado, pago e glosa

**Fato.** Na população principal, o informado soma R$ 154,6 bi, o pago R$ 88,7 bi e a glosa R$ 19,1 bi. A diferença entre informado e pago é R$ 65,9 bi; a glosa corresponde a 29,0% dela (35,4% em S1). O resíduo (informado menos pago menos glosa) é R$ 46,8 bi. 79,4% dos eventos são "fechados" no sentido da ficha do PDA 057 (pago mais glosa de pelo menos informado menos R$ 1). Em cascata, cada evento na primeira classe que o pega: pago zero e glosa zero, 854.408 eventos com R$ 20,6 bi de resíduo (44,0% do resíduo total; em S1, 853.327 eventos e R$ 7,9 bi de informado, `D_pago0_glosa0_s1.csv`: 1.081 eventos de R$ 1 mi ou mais carregam a diferença); evento com item em pacote, 1.626.975 eventos com R$ 22,9 bi (49,0%); pago maior que informado, 260.851 eventos com resíduo negativo de R$ 2,0 bi. O percentual de eventos com pago zero e glosa zero vai de 7,6% (agosto) a 12,7% (dezembro) por mês. Anomalias no principal: 1.838 eventos com glosa maior que o informado; 312.798 com pago maior que o informado; 46.432 com informado zero; nenhum com glosa ou pago negativo.

**Inferência.** Informado menos pago não é glosa: a maior parte da diferença está fora do campo de glosa, e uma parte grande se concentra em eventos sem pagamento e sem glosa e em eventos com pacote. Qualquer cálculo de "perda" que use informado menos pago superestimaria a glosa.

**Hipótese (não testada).** Eventos com pago zero e glosa zero incluem cobrança ainda não processada, rede própria da operadora com rateio e valor preestabelecido; a base não tem o campo que distingue. Desses eventos, 47.805 são fechados (informado de até R$ 1), segundo `A_cascata_total.csv`; o cruzamento com valor preestabelecido não foi medido.

Referência: `A_reconciliacao_total.csv`, `A_cascata_total.csv`, `A_pago0_glosa0_por_mes.csv`, `A_anomalias_total.csv`, `A_reconciliacao_uf_mes.csv`, `A_cascata_uf_mes.csv`, `A_anomalias_por_mes.csv`; script `analysis/10_A_reconciliacao.py`.

*Aviso: cobertura do TISS incompleta e variável por operadora; não é estimativa nacional.*

### B. Eventos com e sem glosa

**Fato.** Ver achados 1 e 2 e os itens 1 e 2. A taxa em valor varia por modalidade (de 2,3% a 18,2% no principal), por porte e por UF; em S1 a faixa entre modalidades se estreita (de 2,3% a 8,9%). A taxa em número varia de 18,5% (Filantropia) a 51,6% (Autogestão).

**Inferência.** A diferença entre as modalidades em valor é sensível ao valor informado (Seguradora cai de 18,2% para 6,0% em S1), e a diferença em número não é. Para comparar grupos, a taxa em número é mais estável; a em valor exige a leitura de S1 ao lado.

**Hipótese.** A taxa em número maior em autogestão e seguradora pode refletir diferenças de regra de análise ou de cobertura de envio entre operadoras; a base não permite testar.

Referência: `B_*.csv`; `analysis/11_B_glosa_eventos.py`.

*Aviso: cobertura do TISS incompleta e variável por operadora; não é estimativa nacional.*

### C. Curva ABC de itens

**Fato.** Ver achado 4 e os itens 3 e 4. A população da curva é de 65.071.223 itens em 7.980.297 eventos (R$ 154,8 bi informados no DET); 2.617.600 itens têm informado e pago nulos e ficam fora; 126.540 itens de eventos R2 ficam fora (`C_00_populacao.csv`). Com a glosa ≥ 1% do informado do evento (`C_02b_sensibilidade_ge1pct.csv`), a classe A passa de 125 para 61 chaves, todas já na classe A da população principal.

**Inferência.** O topo da curva reflete a forma como a cobrança chega ao TISS (grupos consolidados da tabela 63, tabela própria e pacotes), e não a natureza do que foi cobrado. A base não diz quem agrega os itens (hospital ou operadora).

**Hipótese.** Uma curva por procedimento só seria possível com o detalhamento do item em tabela unificada (TUSS 22) e glosa por item; nenhum dos dois está no dado aberto.

Referência: `C_*.csv`; `analysis/20_C_abc.py`, `analysis/21_C_rotulos.py`.

*Aviso: cobertura do TISS incompleta e variável por operadora; não é estimativa nacional.*

### D. Sensibilidade

**Fato.** Taxa em valor total (`D_taxas_por_cenario.csv`): principal 12,4%; S1 6,9%; sem outliers pela regra de D 6,8% (7.902.798 eventos). Corte de outliers: percentil 99,9 do informado é R$ 588.603,95; 77.499 eventos caem em ao menos uma regra (R$ 49,2 bi de informado e R$ 11,9 bi de glosa; `D_cortes_outliers.csv`). Por semestre, a taxa em valor do principal é 6,6% (janeiro a junho) e 17,0% (julho a dezembro); em S1 é 7,7% e 6,2%; sem outliers, 7,6% e 6,1%. A taxa em número é 43,2% e 41,1% nos dois semestres.

**Inferência.** A diferença entre semestres no principal vem de eventos muito grandes, e desaparece nos cenários que os retiram. A taxa em número é estável entre principal e S1 (42,1%), mas não em todos os cortes (30,6% com glosa de pelo menos 1% do informado). Sensibilidade a limiar: 6,6% a 7,2% de R$ 250 mil a R$ 5 mi (`D_limiares_informado.csv`).

**Hipótese.** Os eventos grandes do segundo semestre incluem erros de valor não detectados pela regra R1 (os 564 eventos do achado 3 têm esse perfil); a base não permite confirmar.

Referência: `D_cortes_outliers.csv`, `D_taxas_por_cenario.csv`, `D_grupos_por_cenario.csv`; `analysis/12_D_sensibilidade.py`.

*Aviso: cobertura do TISS incompleta e variável por operadora; não é estimativa nacional.*

### E. Coerência externa com o PDA 057

**Fato.** O PDA 057 (Painel de Indicadores de Glosa, edição de 27/07/2026) publica, por operadora e semestre, só o percentual de glosa inicial e final. Operadoras médico-hospitalares: 644 registros em 2025-01 (janeiro a junho, conforme leitura adotada) e 638 em 2025-02. Mediana entre operadoras da glosa inicial: 2,6% e 2,3%; média simples, 5,4% e 5,2%; glosa final, mediana 2,5% e 2,3%, média 5,2% e 5,0%. No TISS, a taxa em valor no escopo painel (principal, sem valor preestabelecido, evento fechado) é 9,3% no primeiro semestre e 23,0% no segundo; com S1, 8,8% e 7,2%. Seguradora especializada: o PDA tem média simples de glosa inicial de 6,9% (7 operadoras) e 24,1% (6 operadoras) nos dois semestres e mediana de 4,7% e 5,9%; o TISS escopo painel tem 10,5% e 50,7% (S1: 8,5% e 5,6%) (`E_comparacao.csv`, `E_salto_2025_02_pda.csv`). Os eventos R2 são 91,4% do informado bruto da classe Grande/Seguradora no segundo semestre (`E_tiss_r2_contexto.csv`).

**Inferência.** As duas medidas diferem em unidade (taxa ponderada por valor contra mediana e média entre operadoras), em escopo (PDA inclui guias de todos os tipos, ficha não restringe a hospitalar; TISS aberto só internação) e em campo (o dicionário do TISS não diz se a glosa é inicial ou final). O TISS (escopo painel) fica acima da mediana inicial do PDA em 43 dos 46 recortes com valor nas duas bases (total, porte, modalidade e porte por modalidade, nos dois semestres); os 3 restantes somam 6 operadoras no PDA; com S1, o TISS fica acima da mediana em 41 dos 46 recortes, e a distância diminui em 31 dos 46 (`E_contagem_recortes.csv`). Por isso a comparação não valida nem refuta o TISS.

**Hipótese.** O salto da média simples da seguradora no PDA no segundo semestre (de 6,9% para 24,1%, com 6 ou 7 operadoras) pode ter origem semelhante à do erro de escala no TISS; o PDA não tem valores nem operadora identificada neste estudo, então não há como verificar.

Referência: `E_pda057_estatisticas.csv`, `E_tiss_taxas.csv`, `E_comparacao.csv`, `E_diferencas_escopo.csv`, `E_mapeamento_porte_modalidade.csv`, `E_salto_2025_02_pda.csv`, `E_tiss_r2_contexto.csv`, `E_contagem_recortes.csv`; `analysis/13_E_pda057.py`. Figura: `results/figures/f5_tiss_vs_pda057.png`.

*Aviso: cobertura do TISS incompleta e variável por operadora; não é estimativa nacional.*

### G. Item 5: perfil CNES do município

**Fato, inferência e hipótese** estão no item 5 acima. Pontos adicionais: municípios com um único hospital no CNES aparecem no TISS com o município informado (832 municípios, classe "1"), embora a ANS omita o município com um único prestador hospitalar. **Inferência:** a contagem de hospitais do CNES não coincide com a de prestadores hospitalares do TISS (o TISS reúne qualquer prestador que enviou guia de internação, inclusive não hospital); por isso o perfil CNES descreve o município, não os executantes. **Hipótese:** a defasagem entre CNES 202609 e eventos de 2025 altera o perfil de alguns municípios; não foi medida.

Referência: `G_cobertura_ligacao.csv`, `G_contagem_classes.csv`, `G_perfil_tipo.csv`, `G_perfil_natureza.csv`, `G_perfil_natureza_leitos.csv`, `G_cruzamento_tipo_x_natureza.csv`; `analysis/14_G_item5_cnes.py`. A lista por município não é publicada neste repositório; só entram classes agregadas, sem nomes.

*Aviso: cobertura do TISS incompleta e variável por operadora; não é estimativa nacional.*

### H. Dimensões clínicas e contratuais

**Fato.** Taxa em valor, principal / S1 (`H_*.csv`): caráter urgência/emergência 17,7% / 7,4%, eletivo 8,2% / 6,3%; sem informação de caráter (32.119 eventos) 38,6% / 42,5%. Regime de internação hospitalar (82,5% dos eventos) 12,7% / 6,8%, hospital-dia 8,8% / 7,8%, domiciliar 4,9% / 4,3%; sem informação de regime (36.286 eventos) 35,8% / 39,0%. Por capítulo da CID-10 do primeiro diagnóstico, em S1 a taxa vai de 5,1% (transtornos mentais) a 7,8% (osteomuscular), excluído o capítulo XXII (1.009 eventos, 4,2%); em número, de 23,0% (transtornos mentais) a 49,8% (neoplasias). O diagnóstico principal está vazio em 1.905.330 eventos (23,9%). Modelo de remuneração do REM: único 01 (6.104.402 eventos) 18,0% / 6,9%; misto (909.776) 4,6% / 8,2%; sem linha no REM (704.471) com taxa em número de 13,5%.

**Inferência.** Nas categorias com volume relevante, as diferenças em valor diminuem em S1 (capítulos da CID-10 de 5,1% a 7,8%; caráter de 6,3% a 7,4%; regime de 4,3% a 7,8%; tipo de internação, de 4,5% a 7,8%), exceto nas categorias "sem informação" (cerca de 39% a 43% em S1, com 32.119 a 36.286 eventos cada). As diferenças em número entre categorias permanecem (por exemplo, eletivo 38,7% e urgência 47,1% no principal).

**Hipótese.** Eventos sem linha no REM ou sem diagnóstico têm menos glosa em número porque pertencem a operadoras que informam menos campos; a base não permite testar.

Referência: `H_carater_atendimento.csv`, `H_tipo_internacao.csv`, `H_regime_internacao.csv`, `H_capitulo_cid10.csv`, `H_mapa_capitulos_cid10.csv`, `H_modelo_remuneracao.csv`; `analysis/15_H_clinicas.py`.

*Aviso: cobertura do TISS incompleta e variável por operadora; não é estimativa nacional.*

### F. Ambulatorial

Não executada (ver `docs/limites.md`).

---

## Comparação com estudos anteriores

**Nota de escopo.** Foram lidos índices e resumos de estudos anteriores disponíveis ao autor (a lista não é publicada). Nenhum mediu o que este estudo mede: nenhum usa o TISS aberto por evento, nenhum tem curva ABC de procedimentos com e sem glosa, e nenhum usa o TISS republicado em 09/11/2026. O estudo mais próximo (PDA 057 por operadora, com SIB e CADOP) tem outra unidade (operadora, medianas, sem valor ponderado). Não houve importação de números, conclusões ou premissas desses estudos. Serviram só para localizar a URL da ficha técnica do PDA 057 e para saber que o espelho local do TISS é anterior à republicação.

## Reprodutibilidade e revisão

**Recálculo à parte.** Os dez números principais foram recalculados do zero a partir dos dados convertidos, num script à parte (`review/recalculate.py`), escrito só a partir das definições em palavras, sem reaproveitar o código da análise e sem consultar as tabelas nem o perfil da base. Os dez números cobrem: totais brutos; R2; taxa principal e S1; pago sem glosa e pago com glosa (volume, média, mediana); escopo painel por semestre; percentil 99,9; curva ABC pelos dois critérios (soma, chaves e topo). **Divergência zero nos dez números.** Uma lacuna foi encontrada e fechada: o escopo painel combinado com o corte S1 não tinha sido calculado; entrou em `E_tiss_taxas.csv` (população `escopo_painel_s1`) e o valor do recálculo (8,8% e 7,2%) coincide com a tabela. O recálculo também mediu que a soma do pago dos itens do DET fecha com o pago do evento em 8.004.196 de 8.004.199 eventos e que a soma do informado dos itens fecha em 99,2% (61.864 eventos, 0,77%, divergem).

**Leitura adversarial.** Depois do relatório, uma leitura feita para tentar derrubar as conclusões recalculou números nos parquets (`review/adversarial/`; achados em `docs/leitura-adversarial.md`). Os números conferidos fecharam. Os achados foram: (alta) a "faixa de 6,9% a 12,4%" não se sustentava, porque o teto vem de 564 eventos com perfil de R2 e S1 não é piso; (média) concentração de glosa dependente desses eventos, declaração da ANS omitida, S1 chamado de pré-registro sem ser, S1 ausente em pago zero e glosa zero e no peso de pacotes, aviso de cobertura ausente em blocos, extremos de RR e da classe pública movidos por poucos eventos, achado 5 com título e status de inferência inadequados; (baixa) onze itens localizados. Foram corrigidos neste texto, em `docs/limites.md`, `docs/metodo.md` e `docs/resumo.md`, com a Emenda 3 em `docs/definicoes.md` e as tabelas novas `D_limiares_informado.csv`, `D_eventos_ge1mi_glosa99.csv`, `D_pago0_glosa0_s1.csv`, `D_taxa_por_uf_principal_s1.csv`, `B_peso_tabela98_s1.csv` e `E_contagem_recortes.csv`. Desvios que ficaram sem emenda própria (leitos de G por `QT_EXIST`; regime de internação em H; critério de glosa de 1% com 118 eventos a mais em D) estão registrados na Emenda 3.

**O que a revisão não cobre.** Os dez números do recálculo à parte e os recálculos da leitura adversarial (topo, caráter de atendimento de H, pago zero e glosa zero) têm confirmação por um segundo cálculo. Não houve revisão externa por pares. G (item 5), H além do caráter, D além do principal e S1 e as tabelas de UF, porte e modalidade não tiveram recálculo à parte completo. A conferência dos números deste texto contra as tabelas não substitui validação externa.

**Como reproduzir.** Ver `docs/metodo.md` e o README. Limites e riscos de leitura: `docs/limites.md`. Resumo em dez linhas: `docs/resumo.md`. Revisão completa: `docs/revisao.md`. Legendas das figuras: `docs/legendas-figuras.md`.
