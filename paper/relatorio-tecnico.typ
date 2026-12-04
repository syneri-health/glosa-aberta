// Relatório técnico do estudo glosa-aberta.
// Compilar a partir da raiz do repositório:
//   quarto typst compile --root . --font-path paper/fonts paper/relatorio-tecnico.typ paper/glosa-aberta_relatorio-tecnico_v1.0.pdf
// Referências no padrão Vancouver, numeradas pela ordem da primeira citação (lista manual no fim do arquivo).
// Todo número deste texto vem de docs/relatorio.md e das tabelas de results/tables (ver expected/numbers.json).

#let doi-relatorio = "10.5281/zenodo.24810890"
#let doi-codigo = "10.5281/zenodo.24808710"
#let doi-dados = "10.5281/zenodo.24808940"
#let titulo = "O que 8 milhões de internações dizem sobre glosa: estudo descritivo e reprodutível com os dados abertos do TISS hospitalar (ANS, 2025)"
#let titulo-curto = "O que 8 milhões de internações dizem sobre glosa"
#let marinho = rgb("#011E48")
#let ciano = rgb("#30DEF3")
#let cinza = rgb("#52514e")

#set document(title: titulo, author: "Leandro César", date: datetime(year: 2026, month: 12, day: 4, hour: 12, minute: 0, second: 0), keywords: ("glosa", "saúde suplementar", "TISS", "ANS", "dados abertos", "reprodutibilidade", "qualidade de dados"))
#set text(font: "Libertinus Serif", size: 10.5pt, lang: "pt", region: "BR")
#set par(justify: true, leading: 0.62em, spacing: 0.9em)
#set page(
  paper: "a4",
  margin: (x: 2.5cm, top: 2.6cm, bottom: 2.4cm),
  header: context {
    if counter(page).get().first() > 1 [
      #set text(font: "Montserrat", size: 7.5pt, fill: cinza)
      #titulo-curto #h(1fr) doi:#doi-relatorio
      #v(-4pt)
      #line(length: 100%, stroke: 0.4pt + rgb("#d8d8d8"))
    ]
  },
  footer: context [
    #set text(size: 8pt, fill: cinza)
    #h(1fr) #counter(page).display("1 de 1", both: true) #h(1fr)
  ],
)
#set heading(numbering: "1.1")
#show heading: set text(font: "Montserrat", fill: marinho, weight: "bold")
#show heading.where(level: 1): it => { v(0.9em); set text(size: 13pt); it; v(0.3em) }
#show heading.where(level: 2): it => { v(0.5em); set text(size: 11pt); it; v(0.15em) }
#show link: set text(fill: rgb("#0a5c8a"))
#show figure.caption: set text(size: 9pt)
#show figure.caption: set par(justify: false)
#show figure: set block(breakable: false)
#set figure(gap: 0.8em)
#show figure.where(kind: table): set figure.caption(position: top)
#set table(stroke: none, inset: (x: 4pt, y: 3pt))
#show table: set text(size: 8.5pt)
#show table: set par(justify: false)
#show table.cell.where(y: 0): set text(weight: "bold")
#let fonte(texto) = text(size: 8.5pt, fill: cinza)[#texto]
#let regra = table.hline(stroke: 0.6pt + marinho)
#let regra-fina = table.hline(stroke: 0.3pt + rgb("#bbbbbb"))
#let caixa(corpo) = block(fill: rgb("#f3f6fa"), inset: 9pt, radius: 3pt, width: 100%, stroke: (left: 2.5pt + ciano), corpo)

// ---------------------------------------------------------------- primeira página
#block(width: 100%)[
  #box(width: 2.2cm, height: 3pt, fill: ciano)
  #v(0.6em)
  #text(font: "Montserrat", weight: "bold", size: 17pt, fill: marinho, hyphenate: false)[#set par(justify: false); #titulo]
  #v(0.9em)
  #text(font: "Montserrat", weight: "semibold", size: 11pt)[Leandro César] #link("https://orcid.org/0009-0000-4805-0451")[#box(baseline: 15%, circle(radius: 4.6pt, fill: rgb("#A6CE39"), inset: 0pt, align(center + horizon, text(font: "Montserrat", weight: "bold", size: 5pt, fill: white)[iD]))) #text(size: 9pt)[https://orcid.org/0009-0000-4805-0451]]
  #linebreak()
  #text(size: 9.5pt)[Syneri, São Paulo, Brasil]
  #linebreak()
  #text(size: 9.5pt)[Correspondência: #link("mailto:leandro@syneri.ai")[leandro\@syneri.ai] · issues em #link("https://github.com/syneri-health/glosa-aberta")[github.com/syneri-health/glosa-aberta]]
  #v(0.5em)
  #text(size: 9.5pt, fill: cinza)[Relatório técnico, versão 1.0, 04/12/2026. Este documento não passou por revisão por pares. DOI: #link("https://doi.org/" + doi-relatorio)[#doi-relatorio]]
]
#v(0.6em)
#line(length: 100%, stroke: 0.5pt + marinho)

#text(font: "Montserrat", weight: "bold", fill: marinho)[Resumo]
#v(-0.3em)
#set par(justify: true)
#text(size: 9.5pt)[
*Objetivo.* Descrever a glosa em internações com os dados abertos do TISS da ANS, a partir de um pedido de gestão sobre volume e ticket médio, e mostrar o que esses dados permitem e não permitem dizer.
*Dados.* 972 arquivos do TISS hospitalar, eventos de janeiro a dezembro de 2025, edição de 09/11/2026, com 8.004.199 internações.
*Métodos.* Taxa de glosa em valor (glosa dividida pelo valor informado) e em número; separação, sem correção, das internações com algum item cobrado cerca de mil vezes o valor pago; sensibilidade a cortes de valor extremo; recálculo à parte e leitura adversarial.
*Resultados.* No dado bruto, a taxa em valor é 77,1%, um achado de qualidade do dado e não uma taxa: 23.902 internações (0,3%) concentram R\$ 438,4 bi dos R\$ 457,6 bi de glosa. Sem elas, a taxa é 12,4%; com cortes de valor extremo entre R\$ 250 mil e R\$ 5 mi, fica de 6,6% a 7,2%. Em número, 42,1% das internações têm alguma glosa, e nas glosadas a mediana é 4,7% do valor informado. A mediana do valor informado é R\$ 8.620 nas internações pagas com glosa e R\$ 4.396 nas pagas sem glosa.
*Conclusão.* A taxa de glosa depende de como se trata o dado, e a faixa mostra sensibilidade ao corte, não a taxa verdadeira. A base não tem glosa por item, motivo, operadora nem prestador, a cobertura é incompleta e nada aqui é estimativa nacional. As regras de corte foram definidas depois de ver os dados.
]

#text(size: 9pt)[*Palavras-chave:* glosa; saúde suplementar; TISS; ANS; dados abertos; reprodutibilidade; qualidade de dados.]

#v(0.3em)
#text(font: "Montserrat", weight: "bold", fill: marinho)[Abstract]
#v(-0.3em)
#text(size: 9.5pt, lang: "en")[
*Objective.* To describe claim denials (_glosa_) in hospital stays using the open TISS data published by ANS, Brazil's regulator of private health plans, starting from a management request about volume and average ticket, and to show what these data can and cannot say.
*Data.* 972 files of the TISS hospital segment, events from January to December 2025, release of November 9, 2026, with 8,004,199 hospital stays.
*Methods.* Denial rate by value (denied amount divided by billed amount) and by count; separation, without correction, of stays with some item billed at about one thousand times the paid amount; sensitivity to extreme-value cuts; separate recalculation of the headline numbers and an adversarial reading.
*Results.* In the raw data, the rate by value is 77.1%, a data quality finding rather than a rate: 23,902 stays (0.3%) hold R\$ 438.4 billion of the R\$ 457.6 billion denied. Without them, the rate is 12.4%; with extreme-value cuts between R\$ 250 thousand and R\$ 5 million, it is 6.6% to 7.2%. By count, 42.1% of stays have some denial, and among them the median denial is 4.7% of the billed amount. The median billed amount is R\$ 8,620 for stays paid with denial and R\$ 4,396 for stays paid without denial.
*Conclusion.* The denial rate depends on how the data is treated, and the range shows sensitivity to the cut, not the true rate. The data has no denial per item, no reason, no operator and no provider, coverage is incomplete, and nothing here is a national estimate. The cut rules were defined after looking at the data.
]

#text(size: 9pt)[*Keywords:* claim denials; private health insurance; TISS; ANS; open data; reproducibility; data quality.]

#v(0.3em)
#caixa[
#text(size: 9pt)[*Como citar.* César L. O que 8 milhões de internações dizem sobre glosa: estudo descritivo e reprodutível com os dados abertos do TISS hospitalar (ANS, 2025). Relatório técnico, versão 1.0. São Paulo: Syneri; 2026. doi:#link("https://doi.org/" + doi-relatorio)[#doi-relatorio]. Código: doi:#link("https://doi.org/" + doi-codigo)[#doi-codigo]. Dados: doi:#link("https://doi.org/" + doi-dados)[#doi-dados].]
]

#pagebreak()

// ---------------------------------------------------------------- 1. Introdução
= Introdução

Glosa é a parte da cobrança de um prestador que a operadora de plano de saúde recusa depois de analisar a conta. Um executivo hospitalar pediu cinco coisas sobre ela: o volume e o ticket médio das contas pagas sem glosa e das pagas com glosa; a curva ABC dos procedimentos glosados e a dos não glosados; e os mesmos números por tipo de estabelecimento e natureza jurídica do prestador.

Este relatório responde ao pedido com o dado público do TISS hospitalar da Agência Nacional de Saúde Suplementar (ANS) (1) e mostra o que esse dado responde e o que não responde. A base mede internações, não procedimentos: a glosa existe só no evento, e o procedimento só aparece no detalhamento dos itens, sem glosa por item (2). Por isso os itens 1 e 2 do pedido são respondidos em eventos, e os itens 3 e 4 em itens de eventos com e sem glosa. O item 5 só tem uma aproximação fraca, pelo município do prestador.

O estudo é descritivo. Não estima perda nacional, não identifica motivo de glosa, não avalia operadoras, hospitais ou produtos e não diz que uma conta é glosada por ser maior.

// ---------------------------------------------------------------- 2. Dados
= Dados

*Fonte e edição.* Conjunto "Procedimentos Hospitalares por UF" do Padrão TISS, publicado pela ANS no dados.gov.br sob licença Creative Commons Atribuição (1). Foram usados os 972 arquivos de 2025 (27 UFs, 12 meses e 3 tipos de arquivo), todos com data de servidor de 09/11/2026, baixados em 18/11/2026. A lista completa, com URL, data do servidor e SHA-256, está no manifesto do repositório (3).

*Unidade.* O arquivo de eventos (CONS) tem uma linha por internação: um evento de internação existe quando há guia de resumo de internação e pode reunir outras guias a ela ligadas (2). São 8.004.199 eventos. O detalhamento (DET) tem os itens de cada evento, e o arquivo de remuneração (REM), o modelo de remuneração. A conversão para Parquet tem prova de contagem arquivo a arquivo: as linhas do CSV são iguais às do Parquet nos 972 arquivos.

*O que a base não tem.* Não há glosa por item, motivo da glosa, identificação da operadora (só porte e modalidade), identificação do prestador (só município e UF), origem da guia nem indicação de glosa inicial ou final (2). Na ficha técnica do Painel de Indicadores de Glosa, a ANS declara que não recebe o motivo da glosa (4).

*Cobertura e manutenção.* O TISS depende do envio de cada operadora, e a completude varia por operadora e não é observável na base. A taxa medida é a dos eventos presentes, não a do mercado. A ANS marca os dados de 2025 como "em manutenção" no dados.gov.br, e eles podem ser republicados. No fórum do conjunto, em 05/08/2026, a ANS declarou inconsistências em parte das informações financeiras de 2025 enviadas por algumas operadoras, como os valores atípicos em `VL_ITEM_EVENTO_INFORMADO`, e sugeriu filtrar valores fora do padrão (5). Essa resposta se refere à liberação de 18/06/2026, não à de 09/11/2026 usada aqui.

// ---------------------------------------------------------------- 3. Métodos
= Métodos

== Medidas

A *taxa de glosa em valor* é a soma da glosa dividida pela soma do valor informado no recorte. A *taxa em número* é o número de eventos com glosa maior que zero dividido pelo total de eventos. "Pago sem glosa" é o evento com glosa igual a zero e pago maior que zero; "pago com glosa", o evento com glosa e pago maiores que zero. O ticket médio é a média do valor informado por evento, mostrado ao lado da mediana. O *escopo painel*, usado na comparação com o PDA 057, é a população principal restrita a `LG_VALOR_PREESTABELECIDO = 0` e a eventos fechados, isto é, com `VL_EVENTO_PAGO + VL_EVENTO_GLOSA >= VL_EVENTO_INFORMADO - 1`, a regra de guia fechada da ficha do PDA 057 aplicada ao evento.

== Separação dos registros em escala inválida

Um item é marcado quando tem pago maior que zero e valor informado entre 999 e 1.001 vezes o pago (regra R1). O evento com ao menos um item assim (regra R2) fica fora de numerador e denominador das análises: são as 23.902 internações (0,3%) com algum item cobrado cerca de mil vezes o valor pago. Elas foram separadas, não corrigidas, porque dividir o informado por mil não recupera a glosa. A *população principal* é o total menos R2 (7.980.297 eventos). A referência de sensibilidade *S1* retira também os eventos com valor informado de R\$ 1 milhão ou mais (7.975.313 eventos).

== Sensibilidade

A taxa em valor foi recalculada com cortes do valor informado do evento em R\$ 250 mil, 500 mil, 1 mi, 2 mi, 5 mi e 10 mi, por ano e por semestre, e com uma regra de valores extremos (percentil 99,9 do informado e outros critérios). Nenhum evento foi excluído pela própria glosa, para não selecionar pelo desfecho.

== Regras definidas depois de ver os dados

As regras R1, R2 e S1 não são pré-registro. Foram definidas por emenda depois de medir a qualidade do dado, quando a tabela de cenários já mostrava as taxas de topo, e a leitura principal da taxa em valor foi fixada depois da leitura adversarial. A mitigação é a estabilidade da taxa entre limiares muito diferentes, mostrada na @tab-taxas. As definições e emendas, com data e hora, estão publicadas no repositório (3).

== Conferência

A análise foi separada da conferência. Os dez números principais foram recalculados do zero num script à parte, escrito só a partir das definições em palavras e sem reaproveitar o código da análise, e chegaram aos mesmos valores. Depois, o relatório passou por uma leitura adversarial, feita para tentar derrubar as conclusões: ela derrubou uma faixa proposta antes para a taxa em valor (6,9% a 12,4%), e o texto foi corrigido. O estudo foi reexecutado do zero, a partir dos arquivos da ANS e a partir do snapshot publicado (6), com as mesmas tabelas. Não houve revisão externa por pares.

// ---------------------------------------------------------------- 4. Resultados
= Resultados

Em todos os resultados abaixo, a cobertura do TISS é incompleta e variável por operadora, e nenhum número é estimativa nacional.

#figure(
  image("../results/figures/destaque_taxa-depende-do-tratamento_sem-rodape.png", height: 12.5cm),
  caption: [A taxa de glosa em valor depende de como se trata o dado. Glosa dividida pelo valor cobrado, internações de 2025 no TISS aberto. A faixa de 6,6% a 7,2% mostra sensibilidade ao corte, não a taxa verdadeira.\ #fonte[Fonte: ANS, dados abertos do TISS hospitalar, arquivos de 09/11/2026 (1); 8.004.199 internações com eventos de janeiro a dezembro de 2025. Cortes definidos depois de ver os dados.]],
) <fig-destaque>

== Achado 1. Eventos pagos com glosa têm valor informado e pago maiores

A @tab-ticket responde aos itens 1 e 2 do pedido. Os eventos pagos com glosa têm valor informado e pago maiores do que os pagos sem glosa (@fig-f2). A média muda com o corte S1; a mediana quase não muda. Isso é descrição, não causa: evento maior reúne mais itens e mais chance de qualquer glosa. Fora dos dois grupos ficam 854.408 eventos sem glosa e com pago zero e 279.908 com glosa e pago zero.

#figure(
  table(
    columns: (2.6cm, 1.6cm, 1fr, 1fr, 1fr, 1fr, 1fr),
    align: (left, left, right, right, right, right, right),
    regra,
    [Grupo], [População], [Eventos], [Informado médio], [Informado mediana], [Pago médio], [Pago mediana],
    regra-fina,
    [Pago sem glosa], [Principal], [3.763.396], [13.201,88], [4.396,39], [8.942,94], [3.843,87],
    [Pago sem glosa], [S1], [3.761.972], [9.603,03], [4.393,40], [8.892,89], [3.844,31],
    [Pago com glosa], [Principal], [3.082.585], [26.452,82], [8.620,04], [17.861,44], [7.207,71],
    [Pago com glosa], [S1], [3.080.171], [20.026,22], [8.610,13], [17.318,55], [7.202,85],
    [Todos], [Principal], [7.980.297], [19.375,49], [5.620,67], [11.116,78], [3.939,88],
    [Todos], [S1], [7.975.313], [13.531,19], [5.615,21], [10.883,45], [3.939,52],
    regra,
  ),
  caption: [Volume e ticket médio (R\$) dos eventos pagos sem glosa e com glosa.\ #fonte[Fonte: `B_resumo_executivo.csv`.]],
) <tab-ticket>

#figure(
  image("../results/figures/f2_pago_com_sem_glosa.png", height: 13cm),
  caption: [Eventos pagos sem glosa e com glosa: volume, média e mediana do informado e do pago, principal e S1.\ #fonte[Fonte: ANS (1); tabela `B_resumo_executivo.csv`.]],
) <fig-f2>

Por porte e modalidade da operadora (@tab-porte e @fig-f3), a taxa em valor varia muito mais no principal do que em S1: a seguradora especializada cai de 18,2% para 6,0%. A taxa em número é mais estável entre principal e S1. Porte e modalidade são agrupamentos de operadoras, não operadoras, e não ranqueiam desempenho.

#figure(
  table(
    columns: (1fr, auto, auto, auto),
    align: (left, right, right, right),
    regra,
    [Recorte], [Taxa em número], [Taxa em valor (principal)], [Taxa em valor (S1)],
    regra-fina,
    [Autogestão], [51,6%], [9,0%], [8,9%],
    [Cooperativa Médica], [42,7%], [5,0%], [4,9%],
    [Filantropia], [18,5%], [2,3%], [2,3%],
    [Medicina de Grupo], [36,6%], [10,9%], [8,7%],
    [Seguradora Especializada em Saúde], [49,6%], [18,2%], [6,0%],
    [Porte grande], [44,1%], [13,3%], [7,2%],
    [Porte médio], [35,6%], [5,8%], [5,5%],
    [Porte pequeno], [32,7%], [5,8%], [5,8%],
    [Sem beneficiários], [20,3%], [4,7%], [4,7%],
    regra,
  ),
  caption: [Taxa de glosa por modalidade e porte da operadora.\ #fonte[Fonte: `B_taxas_glosa.csv`.]],
) <tab-porte>

#figure(
  image("../results/figures/f3_taxa_porte_modalidade.png", height: 12cm),
  caption: [Taxa de glosa em valor por porte e modalidade da operadora, principal e S1, e taxa em número.\ #fonte[Fonte: ANS (1); tabela `B_taxas_glosa.csv`.]],
) <fig-f3>

== Achado 2. Quatro em cada dez eventos têm glosa, mas a glosa típica é pequena

Na população principal, 3.362.493 de 7.980.297 eventos (42,1%) têm alguma glosa; em S1, também 42,1%. Entre os eventos com glosa e informado positivo, a mediana do percentual glosado é 4,7% do informado do evento; o percentil 75 é 17,7% e o percentil 90, 51,6%. Os 916.719 eventos com glosa abaixo de 1% do informado (27,3% dos glosados) somam 0,3% do valor glosado. Exigir glosa de pelo menos 1% reduz a taxa em número de 42,1% para 30,6% e quase não altera a taxa em valor (12,4% para 12,3%). A taxa em número não é estável em todos os cortes: 42,3% no bruto e 46,9% no escopo painel.

== Achado 3. A taxa em valor depende do tratamento do dado

Nos 8.004.199 eventos brutos, a glosa soma R\$ 457,6 bi sobre R\$ 593,5 bi informados, uma taxa de 77,1%. Dessa glosa, R\$ 438,4 bi vêm das 23.902 internações (0,3%) com algum item cobrado cerca de mil vezes o valor pago, que somam R\$ 438,9 bi de informado. O 77,1% é, portanto, um achado de qualidade do dado, não uma taxa. Sem essas internações, a taxa em valor é 12,4%. Com cortes de valor extremo entre R\$ 250 mil e R\$ 5 mi, fica de 6,6% a 7,2% (@tab-taxas; @fig-destaque e @fig-f1). S1 não é piso: no primeiro semestre, S1 (7,7%) fica acima do principal (6,6%).

#figure(
  table(
    columns: (auto, 1fr, auto),
    align: (left, left, right),
    regra,
    [Tratamento], [População], [Taxa em valor],
    regra-fina,
    [Bruto], [8.004.199 eventos], [77,1%],
    [Principal (sem R2), sem corte], [7.980.297 eventos], [12,4%],
    [Corte em R\$ 250 mil], [principal], [6,6%],
    [Corte em R\$ 500 mil], [principal], [6,8%],
    [Corte em R\$ 1 mi (S1)], [7.975.313 eventos], [6,9%],
    [Corte em R\$ 2 mi], [principal], [7,0%],
    [Corte em R\$ 5 mi], [principal], [7,2%],
    [Corte em R\$ 10 mi], [principal], [7,4%],
    [Regra de valores extremos (percentil 99,9 e outros critérios)], [7.902.798 eventos], [6,8%],
    regra,
  ),
  caption: [Taxa de glosa em valor por tratamento do dado.\ #fonte[Fonte: `q5_cenarios_taxa_glosa.csv`, `D_limiares_informado.csv`, `D_taxas_por_cenario.csv`.]],
) <tab-taxas>

Dentro dos 12,4%, 564 eventos com valor informado de R\$ 1 mi ou mais e glosa de 99% ou mais somam R\$ 11,29 bi de glosa, ou 59,0% da glosa do principal. São 97,2% do segundo semestre, 54,1% de um mesmo bloco de identificadores em que 98,3% dos eventos são R2, e quase todos de seguradoras e medicinas de grupo de porte grande. *Inferência:* o perfil é compatível com o mesmo erro de escala, com razão de item fora da janela de 999 a 1.001. Não está provado, e esses eventos não foram excluídos.

#figure(
  image("../results/figures/f1_qualidade_escala.png", width: 70%),
  caption: [Taxa de glosa em valor e em número por tratamento do dado: bruto, escopo painel, principal, S1 e faixa de cortes de R\$ 250 mil a R\$ 5 mi.\ #fonte[Fonte: ANS (1); tabelas `q5_cenarios_taxa_glosa.csv`, `q2_classes_escala.csv`, `D_limiares_informado.csv`, `D_eventos_ge1mi_glosa99.csv`.]],
) <fig-f1>

== Achado 4. A curva ABC mostra onde está o valor cobrado, não a glosa

Nos itens de eventos com glosa (principal), o valor informado soma R\$ 84,5 bi em 36.919 chaves (tabela e código). Quatro chaves reúnem 61,0%: os grupos consolidados da tabela 63 de diárias, taxas e gases (30,7%), de materiais e OPME (15,0%) e de medicamentos (7,6%), e a tabela própria da operadora (7,7%) (@tab-abc e @fig-f4). Os primeiros procedimentos identificáveis aparecem a partir do 6º posto. O DET não tem glosa por item: todo item de evento com glosa entra na curva, mesmo que a glosa seja ínfima. A curva mede exposição, não o que foi glosado, e reflete a forma como a cobrança chega ao TISS.

#figure(
  table(
    columns: (auto, auto, 1fr, auto, auto),
    align: (right, left, left, right, right),
    regra,
    [Posto], [Tabela e código], [Rótulo], [Valor (R\$)], [% do valor],
    regra-fina,
    [1], [63 / 031], [Diárias, taxas e gases medicinais (grupo)], [25,96 bi], [30,7%],
    [2], [63 / 029], [Materiais e OPME (grupo)], [12,64 bi], [15,0%],
    [3], [00 / tabela própria], [Código criado pela operadora], [6,53 bi], [7,7%],
    [4], [63 / 030], [Medicamentos (grupo)], [6,45 bi], [7,6%],
    [5], [98 / 64618366], [Pacote de operadora], [1,47 bi], [1,7%],
    [6], [22 / 10102019], [Visita hospitalar (paciente internado)], [1,03 bi], [1,2%],
    [7], [22 / 10104020], [Atendimento do intensivista em UTI (plantão de 12 horas)], [731,2 mi], [0,9%],
    [8], [98 / 64150330], [Pacote de operadora], [634,1 mi], [0,8%],
    [9], [22 / 31309054], [Cesariana], [361,2 mi], [0,4%],
    [10], [98 / 84561866], [Pacote de operadora], [265,7 mi], [0,3%],
    regra,
  ),
  caption: [Maiores chaves da curva ABC nos itens de eventos com glosa, população principal.\ #fonte[Fonte: `C_02_top50.csv`.]],
) <tab-abc>

#figure(
  image("../results/figures/f4_abc_criterio1.png", height: 17.5cm),
  caption: [Curva ABC pelo critério 1 (valor informado dos itens de eventos com glosa): maiores chaves e, abaixo, maiores procedimentos identificáveis sem tabela própria, pacotes e tabela 63.\ #fonte[Fonte: ANS (1); tabelas `C_02_top50.csv`, `C_04b_top10_entram_saem.csv`, `C_01_classes.csv`.]],
) <fig-f4>

== Achado 5. O dado aberto não permite tabular por tipo de estabelecimento

O TISS aberto não tem CNES, CNPJ, tipo de estabelecimento nem natureza jurídica do prestador; o município é omitido quando houve um único prestador hospitalar no ano (2). Nenhum documento consultado declara o motivo da omissão do prestador. O Decreto 7.724/2012 poderia sustentar sigilo concorrencial, mas a ANS não o invocou (7), e pessoa jurídica não é dado pessoal na LGPD (8). Uma aproximação ecológica pelo perfil CNES do município do prestador é resultado secundário e frágil: descreve o município, não o hospital, e não autoriza dizer que um tipo de hospital sofre menos glosa.

// ---------------------------------------------------------------- 5. Discussão
= Discussão

Para um gestor, a mensagem principal é que não existe uma taxa de glosa única nesse dado. O número que se lê depende de como se tratam os valores informados: 77,1% no dado bruto, 12,4% sem as internações com algum item cobrado cerca de mil vezes o valor pago e de 6,6% a 7,2% com cortes de valor extremo. A faixa mostra a sensibilidade ao corte, e o corte também retira internações longas e legítimas. Em número, a glosa é frequente (42,1% das internações), mas a típica é pequena (mediana de 4,7% do informado nas glosadas).

O dado permite descrever volume, ticket e onde se concentra o valor cobrado. Não permite dizer qual procedimento foi glosado, por que foi glosado, nem comparar operadoras ou hospitais. Informado menos pago não é glosa: na população principal, a glosa corresponde a 29,0% dessa diferença, e qualquer cálculo de perda baseado nela superestimaria a glosa.

*Checagem de coerência com o PDA 057.* O Painel de Indicadores de Glosa publica só o percentual por operadora e semestre, sem denominador (4, 9). A mediana entre operadoras da glosa inicial foi 2,6% e 2,3% nos dois semestres de 2025. No TISS, a taxa em valor no escopo painel é 9,3% e 23,0%; com S1, 8,8% e 7,2% (@fig-f5). As duas medidas diferem em unidade, escopo e campo, e o segundo semestre do TISS depende de eventos de R\$ 1 mi ou mais. A comparação não valida nem refuta o TISS; é só uma checagem de coerência.

#figure(
  image("../results/figures/f5_tiss_vs_pda057.png", height: 13cm),
  caption: [Taxa do TISS no escopo painel (com e sem S1) e mediana entre operadoras do PDA 057, por porte e semestre. Unidades diferentes; não são diretamente comparáveis.\ #fonte[Fonte: ANS (1, 9); tabela `E_comparacao.csv`.]],
) <fig-f5>

// ---------------------------------------------------------------- 6. Limitações
= Limitações

- *Cobertura.* O TISS depende do envio das operadoras; a completude varia e não é observável. Nada aqui é estimativa nacional.
- *Ausências na base.* Sem glosa por item, motivo, operadora, prestador, origem da guia ou distinção entre glosa inicial e final.
- *Qualidade do valor informado.* A regra R2 pode deixar passar erros sem razão exata de mil vezes; os 564 eventos de R\$ 1 mi ou mais com glosa de 99% ou mais têm perfil compatível com esse erro, sem prova.
- *Regras definidas depois de ver os dados.* R2 e S1 não são pré-registro; a estabilidade entre limiares é mitigação, não prova de neutralidade.
- *Eventos sem fechamento.* Só 79,4% dos eventos são fechados (pago mais glosa de pelo menos informado menos R\$ 1); 854.408 têm pago e glosa zero.
- *Curva ABC.* Tabela 63, tabela própria e pacotes não identificam procedimento; a curva mede exposição, não glosa.
- *Republicação.* A ANS pode republicar os dados de 2025; uma nova edição pode mudar os números.
- *Sem inferência estatística.* Não há intervalos de confiança nem testes; as diferenças são descritivas.
- *Recálculo parcial.* Os números principais foram recalculados à parte; outras análises não tiveram recálculo completo, e não houve revisão externa por pares.

// ---------------------------------------------------------------- 7. Disponibilidade
= Disponibilidade de dados e código

Código, tabelas, figuras, relatório completo, método, limites, revisão e leitura adversarial estão em #link("https://github.com/syneri-health/glosa-aberta")[github.com/syneri-health/glosa-aberta], arquivado no Zenodo (DOI do código, válido para todas as versões: #link("https://doi.org/" + doi-codigo)[#doi-codigo]) (3). O snapshot dos dados convertidos tem DOI próprio: #link("https://doi.org/" + doi-dados)[#doi-dados] (6). A documentação está em #link("https://syneri-health.github.io/glosa-aberta/")[syneri-health.github.io/glosa-aberta]. Os números principais são conferidos por `make check-numbers` contra `expected/numbers.json`.

// ---------------------------------------------------------------- 8. Declarações
= Declarações

*Conflito de interesses.* O autor é cofundador e CTO da Syneri, que desenvolve software para o ciclo de receita da saúde suplementar, incluindo análise de glosa. Este estudo não avalia nenhum produto.

*Financiamento.* Sem financiamento externo.

*Ética e privacidade.* Usa apenas dados abertos publicados pela ANS, sem identificação de pacientes, prestadores ou operadoras.

*Acesso à informação.* Um pedido pela Lei de Acesso à Informação (10) à ANS (protocolo 25072.075565/2026-75, registrado em 18/11/2026) está em andamento em 04/12/2026, com prazo de resposta da ANS em 08/12/2026.

*Licença.* Este relatório é distribuído sob a licença Creative Commons Atribuição 4.0 Internacional (CC BY 4.0), que permite copiar, redistribuir e adaptar o material para qualquer fim, desde que se atribua o crédito ao autor. Os dados de origem são da ANS, publicados sob Creative Commons Atribuição.

// ---------------------------------------------------------------- 9. Referências
#heading(numbering: none)[Referências]
#set text(size: 9pt)
#set par(justify: false)
#let u(x) = link(x)[#x]
#enum(numbering: "1.", spacing: 0.7em,
  [Agência Nacional de Saúde Suplementar. Procedimentos Hospitalares por UF: dados abertos do Padrão TISS [Internet]. Brasília: ANS; 2026 [citado 18 nov 2026]. Arquivos de 2025 com data de servidor de 09/11/2026. Disponível em: #u("https://dados.gov.br/dados/conjuntos-dados/procedimentos-hospitalares-por-uf")],
  [Agência Nacional de Saúde Suplementar. Dicionário de variáveis do TISS a partir de 2023 [Internet]. Brasília: ANS; 2026 [citado 18 nov 2026]. Versão de 11/11/2026. Disponível em: #u("https://dadosabertos.ans.gov.br/FTP/PDA/TISS/DICIONARIO/Dicionario_de_variaveis_a_partir_de_2023.ods")],
  [César L. glosa-aberta: an open, reproducible look at claim denials in Brazil's public TISS hospital data [software]. Zenodo; 2026. doi:#link("https://doi.org/10.5281/zenodo.24808710")[10.5281/zenodo.24808710]],
  [Agência Nacional de Saúde Suplementar. Indicadores do Painel de Glosa (PDA 057): ficha técnica [Internet]. Brasília: ANS [citado 18 nov 2026]. Disponível em: #u("https://www.gov.br/ans/pt-br/arquivos/acesso-a-informacao/perfil-do-setor/dados-e-indicadores-do-setor/painel-de-indicadores-de-glosa/indicadores_do_painel_de_glosa.pdf")],
  [Agência Nacional de Saúde Suplementar. Resposta no fórum do conjunto Procedimentos Hospitalares por UF sobre inconsistências nas informações financeiras de 2025 [Internet]. dados.gov.br; 5 ago 2026 [citado 18 nov 2026]. Refere-se à liberação de 18/06/2026. Disponível em: #u("https://dados.gov.br/dados/conjuntos-dados/procedimentos-hospitalares-por-uf")],
  [César L. glosa-aberta · snapshot dos dados do TISS hospitalar 2025 (ANS, republicação de 09/11/2026) [conjunto de dados]. Versão 1.0.0. Zenodo; 2026. doi:#link("https://doi.org/10.5281/zenodo.24808940")[10.5281/zenodo.24808940]],
  [Brasil. Decreto nº 7.724, de 16 de maio de 2012 [Internet]. Brasília: Presidência da República; 2012 [citado 18 nov 2026]. Disponível em: #u("https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2012/decreto/d7724.htm")],
  [Brasil. Lei nº 13.709, de 14 de agosto de 2018. Lei Geral de Proteção de Dados Pessoais (LGPD) [Internet]. Brasília: Presidência da República; 2018 [citado 18 nov 2026]. Disponível em: #u("https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm")],
  [Agência Nacional de Saúde Suplementar. Painel de Indicadores de Glosa (PDA 057): dados abertos [Internet]. Brasília: ANS; 2026 [citado 18 nov 2026]. Edição de 27/07/2026. Disponível em: #u("https://dadosabertos.ans.gov.br/FTP/PDA/painel_de_glosas-057/")],
  [Brasil. Lei nº 12.527, de 18 de novembro de 2011. Lei de Acesso à Informação [Internet]. Brasília: Presidência da República; 2011 [citado 18 nov 2026]. Disponível em: #u("https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12527.htm")],
)
