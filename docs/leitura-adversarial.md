# Leitura adversarial do relatório (glosa hospitalar, TISS aberto 2025)

Data: 18/11/2026. Objetivo: contradizer `docs/relatorio.md`, `docs/resumo.md`, `docs/limites.md`, `docs/metodo.md`, `docs/definicoes.md` e `docs/legendas-figuras.md` com evidência. Nenhum arquivo existente foi alterado durante a leitura. As consultas feitas para esta leitura estão em `review/adversarial/` (`checagens.py`, `checagens_c.py`, `checagens_564.py`), com as saídas nos `*.out` de mesmo nome. As consultas usam DuckDB sobre `cons.parquet`, `det.parquet` e `$GLOSA_DATA_DIR/derived/flags_evento.parquet`. A marca R2 vem do `flags_evento.parquet` gerado pela análise, então estes recálculos independem dos scripts e tabelas, mas **não** da marcação de R2. A lista interna por município não foi aberta.

As referências de linha ("l.109", "RESUMO l.4") apontam para a versão do relatório lida na época, antes das correções; os nomes de arquivo foram atualizados para a estrutura deste repositório.

Gravidade: **alta** quando muda uma conclusão ou um número do topo; **média** quando muda a leitura de um resultado ou viola uma regra do próprio estudo; **baixa** quando é erro localizado.

---

## Resumo por gravidade

| # | Grav. | Problema | Onde |
|---|---|---|---|
| A1 | alta | A "faixa honesta de 6,9% a 12,4%" não se sustenta. O teto de 12,4% vem de 564 eventos (0,007%) com glosa de 99% ou mais sobre informado de R$ 1 mi ou mais. Eles somam 59% da glosa do principal e têm o perfil do R2: Seguradora ou Medicina de Grupo de porte grande, set–nov, metade no bloco de ID 74139. S1 também não é piso: 6,8% sem outliers e 6,6% com corte em R$ 250 mil. | Achado 3, RESUMO l.4, LIMITES 12 |
| M1 | média | O título do Achado 2, "poucos eventos concentram o valor glosado", é efeito desses mesmos 564 eventos: a concentração é de 64,1% no principal e de 13,1% em S1. | Achado 2 |
| M2 | média | O relatório omite uma declaração da ANS que está na pasta: as inconsistências em `VL_ITEM_EVENTO_INFORMADO` vêm de dados "enviados por algumas operadoras", e a ANS recomenda excluir outliers. O texto diz só "origem não determinável" e "não verificado se o aviso se refere ao mesmo problema". | Achado 3, LIMITES 10–11 |
| M3 | média | S1 é chamado de "pré-registrado", mas a Emenda 1 foi gravada 51 s depois da tabela que já tinha 12,4%, 6,9% e 42,1%. Mitigação: o resultado é estável para limiares entre R$ 250 mil e R$ 5 mi. | "Como ler", DEFINICOES l.1 |
| M4 | média | A regra "S1 ao lado de todo resultado em valor" é violada em A (pago zero e sem glosa: R$ 20,6 bi contra R$ 7,9 bi) e na composição da curva ABC (tabela 98 nos eventos sem glosa: 50,6% contra 21,8%). | RELATORIO l.109, 161, 205; LIMITES 13, 17 |
| M5 | média | O aviso de cobertura pré-registrado "junto de cada resultado nacional" falta em "Respostas ao pedido" (itens 1 a 5) e nas seções A a H. | DEFINICOES l.68 |
| M6 | média | Extremos movidos por um ou poucos eventos sem aviso: RR (46,7%) é um evento só; a classe pública de G (24,2%) depende de 7 eventos. | RELATORIO l.129, 189 |
| M7 | média | No Achado 5, o título diz "só em S1", mas a classe sem fins lucrativos já é a menor no principal. "Escolha de desenho e de risco" aparece como fato, e o resumo do fundamento omite o Decreto 7.724 e o "conteúdo sigiloso = SIM". | Achado 5 |
| B1–B11 | baixa | Taxa em número "em qualquer corte"; 91,3% em vez de 91,4%; "não são fechados"; "só especializados fundida" (classe vazia); critério de 1% com 118 eventos de diferença entre C e D; desvios sem emenda; legenda F5; nota do PDA; atribuição de artigos e da meta de 2027; lista de "não verificado"; atribuição da tabela 63 ao hospital. | ver abaixo |

---

## Gravidade alta

### A1. A faixa de 6,9% a 12,4% não é honesta: o teto é feito por 564 eventos com perfil de R2, e o piso não é piso

**Evidência.**
- **O teto depende de 564 eventos.** No principal, 564 eventos têm informado de R$ 1 mi ou mais e glosa de pelo menos 99% do informado. Somam R$ 11,29 bi de glosa sobre R$ 11,31 bi informados, ou **59,0%** da glosa do principal, que é de R$ 19,13 bi (`checagens_c.out`). `B_pct_glosado_faixas.csv` mostra o mesmo: na faixa de 99% ou mais, a glosa vai de R$ 12,27 bi no principal para R$ 0,98 bi em S1.
- **Perfil dos 564 eventos** (`checagens_564.out`):
  - 547 são de Seguradora ou Medicina de Grupo de porte grande no 2º semestre (479 Seguradora/Grande com R$ 9,62 bi; 68 Medicina de Grupo/Grande com R$ 1,30 bi).
  - 453 caem entre setembro e novembro (69, 200 e 184).
  - **54%** estão no bloco de ID 74139xxxxx. Pela Emenda 1, 98,3% dos eventos desse bloco têm o sinal de R2.
  - O R2 tem a mesma concentração (Emenda 1; `E_tiss_r2_contexto.csv`).
  - *Inferência:* são, em boa parte, o mesmo erro de escala, com razão de item fora da janela de 999 a 1.001. Não está provado, mas é a leitura que os dados favorecem, e o próprio relatório a levanta como hipótese em D.
- **O piso também não é piso.**
  - O próprio Achado 3 traz 6,8% sem outliers no parágrafo anterior à "faixa".
  - Com outro limiar no lugar de R$ 1 mi, S1 dá 6,6% (R$ 250 mil), 6,8% (R$ 500 mil), 7,0% (R$ 2 mi) e 7,2% (R$ 5 mi) (`checagens.out`).
  - No 1º semestre, S1 (7,7%) fica **acima** do principal (6,6%), e o mesmo ocorre em AL, CE, MA, PA, RO e SE (`D_taxas_por_cenario.csv`, `B_taxas_glosa.csv`).
  - *Diagnóstico, não proposta de corte:* retirar só os 564 eventos dá 5,5%. Esse corte seleciona pela glosa (o desfecho), por isso cai por construção. Serve apenas para mostrar o peso desses eventos.
- **A ANS recomenda o corte.** Ela orienta "filtros e tratamentos para identificação e exclusão de valores fora do padrão (outliers)" (fórum do conjunto "Procedimentos Hospitalares por UF" no dados.gov.br, https://dados.gov.br/dados/conjuntos-dados/procedimentos-hospitalares-por-uf).

**Por que muda a conclusão.** O RESUMO (l.4) e o Achado 3 dizem que a base sustenta uma faixa de 6,9% a 12,4% "sem como indicar um ponto dentro dela". Pelos dados, qualquer corte de valor extremo entre R$ 250 mil e R$ 5 mi cai entre 6,6% e 7,2%. O 12,4% existe porque o principal mantém 564 eventos com o perfil do erro que o próprio estudo já retirou.

**Correção sugerida.** Escrever algo como: "com corte de valor extremo entre R$ 250 mil e R$ 5 mi, 6,6% a 7,2%; sem corte, 12,4%, valor em que 59% da glosa vem de 564 eventos com glosa total de R$ 1 mi ou mais, concentrados no mesmo grupo e nos mesmos meses do erro de escala (inferência)". Acrescentar a sensibilidade de limiar em D e dizer que S1 não é piso.

---

## Gravidade média

**M1. O título do Achado 2 é efeito dos 564 eventos.** "Poucos eventos concentram o valor glosado" se apoia em 6,0% dos eventos com 64,1% da glosa, no principal. Em S1, essa faixa tem 13,1%, e a maior fatia passa a ser a de 10% a 50% de glosa, com 44,5% (`B_pct_glosado_faixas.csv`). Dos R$ 12,27 bi da faixa de 99% ou mais, R$ 11,29 bi são dos 564 eventos de A1. *Correção:* tirar a concentração do título ou apresentá-la só com o par principal e S1 e o aviso de A1.

**M2. O relatório omite a declaração da ANS sobre a origem.**
- No fórum do conjunto hospitalar no dados.gov.br:
  - 21/07/2026, relato de usuário: "pico de valores na coluna VL_ITEM_EVENTO_INFORMADO, principalmente nas categorias medicina de grupo e seguradora [...] em outubro e novembro".
  - resposta à mesma thread, em nome da ANS (05/08/2026): "A ANS identificou inconsistências em parte das informações financeiras **enviadas por algumas operadoras** relativas a 2025 [...] como os observados na variável VL_ITEM_EVENTO_INFORMADO."
- O padrão descrito coincide com R2 e com os 564 eventos de A1.
- O relatório diz que a origem "não é determinável" (Achado 3, l.62; LIMITES 11) e "não foi verificado se o aviso se refere ao mesmo problema" (LIMITES 10). Não está errado dizer que a base, sozinha, não determina a origem. Mas a declaração da ANS está na pasta e falta no texto.
- Ressalva: a resposta trata da liberação de 18/06/2026, e o estudo usa a de 09/11/2026.
- *Correção:* "A ANS declarou (fórum do dados.gov.br, 05/08/2026) que há valores atípicos em `VL_ITEM_EVENTO_INFORMADO` enviados por algumas operadoras e recomendou excluir outliers. O padrão relatado coincide com o medido (inferência; edição anterior)." Pôr no Achado 3, não só no LIMITES.

**M3. "Pré-registrado" é verdadeiro só na forma.**
- Horários: `q5_cenarios_taxa_glosa.csv`, com 12,4%, 6,9% e 42,1%, foi gravado às 16:35:13; a Emenda 1 tem carimbo de 16:36:04; `B_taxas_glosa.csv` é de 16:38:42.
- A Emenda cita "12,4% (principal) para 6,9% (S1)". S1 foi definido conhecendo o efeito no número de topo, embora `docs/definicoes.md` diga "escritas antes de qualquer resultado de B a E" e o "Como ler" diga "Regra pré-registrada na Emenda 1".
- *Mitigação medida:* o resultado é estável para limiares de R$ 250 mil a R$ 5 mi, então não há sinal de escolha oportunista do corte.
- *Correção:* "regra definida por emenda após medir a qualidade do dado (q1 a q7), cuja saída já incluía as taxas de topo; ver sensibilidade de limiar".

**M4. S1 falta onde ele muda o número.**
- *Pago zero e sem glosa (item 1 e seção A).* No principal são 854.408 eventos, R$ 20,6 bi e média de R$ 24.070. Em S1 são 853.327 eventos, **R$ 7,9 bi** e média de **R$ 9.306** (`checagens.out`). Ou seja, 1.081 eventos carregam R$ 12,6 bi.
  - O RELATORIO l.109 e l.205 ("44,0% do resíduo") e o LIMITES 13 trazem só o principal.
  - `A_cascata_total.csv` não tem linha de S1.
- *Composição da curva ABC.* Nos eventos sem glosa, a tabela 98 tem 50,6% do valor no principal e **21,8%** em S1; a tabela 63 vai de 32,6% para 51,7%. Nos eventos com glosa, a tabela 98 vai de 21,2% para 16,1% (`checagens_c.out`).
  - O RELATORIO l.161, o LIMITES 17, `C_03` e `C_06` não trazem S1.
  - A curva sem glosa perde 37% do valor com S1 (de R$ 70,3 bi para R$ 44,1 bi).
- *Correção:* acrescentar S1 em `A_cascata_total`, `C_03` e `C_06` e citar o par no texto.

**M5. Falta o aviso de cobertura junto dos resultados nacionais.** A regra `docs/definicoes.md` l.68 pede "aviso junto de cada resultado nacional". O RELATORIO tem o aviso geral (l.5) e a linha de aviso só nos cinco achados (l.40, 54, 66, 76, 86). Não há aviso em "Respostas ao pedido", que são as tabelas dos itens 1 a 5, as taxas por porte, modalidade e UF e a curva ABC, nem nas seções A, B, C, D, E e H. São justamente os trechos com mais chance de ser copiados soltos. O aviso geral mitiga, mas não cumpre a regra. *Correção:* uma linha de aviso por bloco.

**M6. Extremos que um ou poucos eventos movem.**
- "De 5,4% (CE) a 46,7% (RR) no principal" (l.129). Em RR há **um** evento de cerca de R$ 34 mi com glosa praticamente total (`checagens.out`), e é ele que leva RR de 13,3% para 46,7%. O par com S1 está na linha, mas o leitor não fica sabendo que é um evento só.
- A classe pública de G cai de 24,2% para 7,3% com a saída de **7** eventos (22.603 − 22.596, `G_perfil_natureza.csv`). O texto diz apenas "classe pequena".
- *Correção:* informar quantos eventos movem cada extremo citado.

**M7. Achado 5: título, status de inferência e fundamento.**
- *Título.* "Taxa menor onde predominam hospitais sem fins lucrativos, **só em S1**." A classe também é a menor no principal: 4,7% contra 8,9% a 24,2%. O que só vale em S1 é a robustez da posição.
- *Tamanho da classe.* Por contagem de hospitais, a classe tem 20 municípios e 114.542 eventos (1,4%). Pela versão por leitos, tem 44 municípios e 419.079 eventos (5,3%), e em S1 a margem é de 5,4% contra 5,7% do agregado, ou seja 0,3 p.p. sem teste. G não teve recálculo à parte. O resultado é fraco demais para estar entre os "cinco para a gestão".
- *Inferência dada como fato.* "É uma escolha de desenho e de risco da ANS" (l.80). O `docs/fundamento.md` diz "Decisão técnica e de risco da ANS, **a confirmar com ela**" (C) e chama o desenho de inferência (Conclusão 2).
- *Fundamento incompleto no achado.* O resumo ("sem vedação legal específica [...] pessoa jurídica não é dado pessoal") omite dois pontos que o `docs/fundamento.md` registra:
  - o Decreto 7.724, art. 5º, § 2º, descrito como "o dispositivo que melhor sustentaria sigilo concorrencial de operadora/prestador";
  - o inventário do PDA 2026-2028, que marca a base TISS como "Possui conteúdo sigiloso? = SIM" (A5).
- *Correção:* rotular como inferência e citar os dois pontos no achado.

---

## Gravidade baixa

- **B1. Taxa em número "em qualquer corte" ou "em todos esses cortes"** (RESUMO l.4; Achado 3 l.58). Os valores são: bruto 42,3%, sem outliers 42,3%, escopo painel 46,9%, critério de 1% 30,6%, semestres 43,2% e 41,1%. A estabilidade só vale entre o principal e S1. *Correção:* "42,1% no principal e em S1".
- **B2.** "91,3%" (l.245). `E_tiss_r2_contexto.csv` dá 0,91360, logo **91,4%**.
- **B3.** LIMITES 13 e `E_diferencas_escopo.csv` dizem que os 854.408 eventos com pago zero e glosa zero "não são fechados". Na verdade, 47.805 deles são fechados, porque têm informado de até R$ 1 (`A_cascata_total.csv`). Esses só ficam fora do escopo painel se tiverem valor preestabelecido, e esse cruzamento não foi medido nesta leitura.
- **B4.** "A classe 'só especializados' tem menos de 4 municípios e foi fundida ao agregado" (l.193; LIMITES 26). O agregado é idêntico nas três tabelas de perfil, com 1.182 municípios e 706.930 eventos. Isso é exatamente a soma das classes 1 e 2–3 de `G_contagem_classes.csv`: 832 + 350 municípios e 160.835 + 546.095 eventos. Tipo e natureza somam 263 municípios. Logo a classe tem **zero** municípios com 4 ou mais hospitais, e nada foi fundido.
- **B5.** O critério "glosa ≥ 1%" difere entre C e D. `C_02b` conta 2.445.656 eventos, e D conta 2.445.774. A diferença são os 118 eventos com informado de até zero e glosa positiva, que D trata como ≥ 1% e C não. O critério não está declarado.
- **B6. Desvios sem emenda.**
  - A Emenda 2 define leitos por `LEITHOSP`, mas usou-se `QT_EXIST` do LT. O desvio está registrado no METODO e no LIMITES 24, mas não como emenda.
  - Regime de internação não está no H pré-registrado (DEFINICOES l.62) e aparece no relatório.
- **B7.** A legenda F5 afirma como fato que o PDA tem "todas as guias (inclui ambulatorial)". O LIMITES 29 e o `E_diferencas_escopo.csv` dizem que é inferência.
- **B8.** A nota sobre o PDA (l.88) diz que o 2º semestre "depende do mesmo erro de escala já tratado no achado 3". O R2 está fora do escopo painel, e o que move os 23,0% são os eventos de R$ 1 mi ou mais (LIMITES 31). A1 sustenta essa ligação, mas como inferência, e o texto deveria nomear os eventos de R$ 1 mi ou mais.
- **B9.** A l.176 atribui a mesma descrição ("vantagem competitiva") ao art. 5º, § 2º, e ao art. 6º, I, do Decreto 7.724. O art. 6º, I, trata de sigilos previstos em lei (`docs/fundamento.md` B). Na l.178, a meta de 31/05/2027 aparece ligada à consulta pública, mas é a meta de publicação da base "Dados Consolidados do TISS" (`docs/fundamento.md` F).
- **B10.** A lista de "não verificado" (l.179) omite o que o `docs/fundamento.md` (B, G) declara não lido ou lido em parte: Plano 2024-2026, Relatório de Monitoramento 2024-2026, Lei 6.404 e Leis 9.656 e 9.961 só em trechos.
- **B11.** A l.227 diz que "o topo da curva reflete a forma como **o hospital** envia a cobrança". O dicionário do DET não diz quem agrega os itens na tabela 63, e o conjunto é "obtido dos dados enviados pelas operadoras" (`docs/fundamento.md` E). Atribuir a consolidação ao hospital não tem fonte. *Correção:* "a forma como a cobrança chega ao TISS".

---

## O que foi verificado e fecha (sem problema)

- **Itens 1 e 2:**
  - 3.763.396 + 3.082.585 + 854.408 + 279.908 = 7.980.297.
  - Com glosa (3.362.493) mais sem glosa (4.617.804) dá o total.
  - Pago sem glosa (R$ 33,66 bi) mais pago com glosa (R$ 55,06 bi) = R$ 88,72 bi, que é o pago do principal; os grupos de pago zero somam zero.
  - S1 fecha igual. Médias, medianas e somas de glosa (l.111) batem com `B_resumo_executivo.csv`.
- **Recortes:** a soma por porte e a soma por modalidade dão 7.980.297. A tabela de porte e modalidade e os extremos de UF batem com o CSV.
- **Topo, recalculado nos parquets:** principal com 7.980.297 eventos, 12,37% em valor e 42,13% em número; S1 com 7.975.313 eventos e 6,92%; caráter de atendimento (H); classe pago zero e glosa zero (A). Tudo coincide.
- **Diferenças de população:** R2 = bruto − principal (R$ 438,9 bi de informado; R$ 438,4 bi de glosa). Principal − S1 = 4.984 eventos, R$ 46,7 bi de informado e R$ 11,7 bi de glosa (`q6`).
- **A:**
  - Resíduo (R$ 46,8 bi), 29,0% e 35,4%, 79,4% fechados, cascata e anomalias batem.
  - Pago zero e glosa zero por mês: 7,6% (agosto) a 12,7% (dezembro).
  - `q1` (132.940; 84.284) e `q7` (99,2%; 99,99996%) batem.
- **B e D:** faixas e quantis (4,7%, 17,7%, 51,6%), critério de 1% (30,6%; 12,3%), semestres e outliers (77.499 eventos; 7.902.798 restantes) batem.
- **C:**
  - Com glosa (R$ 84,50 bi) mais sem glosa (R$ 70,28 bi) dá R$ 154,78 bi, que é o informado do DET em `C_00`.
  - Itens: 65.071.223 + 2.617.600 + 126.540 = 67.815.363.
  - Batem com os CSV: classes e chaves, topo 10, 61,0%, 37,9%, 54,5%, 21,2%, 7,7%, 14,8%, 29,1%, 406 chaves, R$ 14,0 bi, critério 2 (4 chaves; 78,5%), 82 chaves comuns, ρ de 0,82, 61 chaves no critério de 1% e os cinco procedimentos de `C_04b` (incluindo R$ 190,9 mi).
- **E:** medianas e médias do PDA, escopo painel (9,3% e 23,0%; 8,8% e 7,2%), Seguradora (10,5% e 50,7%; 8,5% e 5,6%), 43 de 46 e 31 de 46, e a faixa da F5 (5,9% a 9,2%; 1,6% a 4,6%, juntando medianas inicial e final) batem.
- **G:**
  - As cinco classes de natureza somam 7.975.185 eventos e 1.445 municípios. Com 3.158 omitidos e 1.954 sem hospital, dão 7.980.297.
  - As classes de contagem somam 1.445 municípios.
  - A tabela do item 5 bate integralmente.
- **H:** todas as taxas citadas e os intervalos de S1 por dimensão batem.
- **Linguagem causal e generalização:**
  - Os achados têm "o que não se pode concluir".
  - A ABC é lida como exposição, e não como glosa, em todo o texto.
  - Porte e modalidade não são lidos como operadora.
  - O item 5 é rotulado como ecológico.
  - A hipótese com "porque" (H) está rotulada como hipótese.
  - As exceções estão em M7 e B11.
- **Reidentificação (categoria 6):**
  - Nenhum município, código IBGE ou estabelecimento aparece no relatório, nas legendas ou nos CSV publicados.
  - Nenhuma classe de G tem menos de 4 municípios; a menor, `so_gerais | predominante_publica`, tem exatamente 4.
  - Os códigos de pacote da tabela 98 do topo aparecem em 15 a 21 UFs e 38 a 113 municípios prestadores cada, com no máximo 54% dos eventos num município. Não isolam prestador.
  - Observação: as classes de G são função determinística do CNES público, então a lista "interna" é reconstruível por qualquer pessoa. Não há risco incremental, porque o TISS aberto já publica o município.
- **Contaminação residual em S1:** os eventos com todos os itens múltiplos de 10 (264.979 eventos, taxa de 8,3%) não mexem em S1: tirá-los leva a taxa de 6,92% para 6,89%.

---

## Segunda passada (18/11/2026, depois da reescrita das 17:19–17:57)

Foram conferidos só os trechos novos ou alterados de RELATORIO (achados 2 a 5, "Como ler", itens 1 a 5, seções A a H), RESUMO, LIMITES (10–13, 17, 24–27, 29, 31), LEGENDAS F5 e DEFINICOES (Emenda 3), contra `D_limiares_informado.csv`, `D_eventos_ge1mi_glosa99.csv`, `D_pago0_glosa0_s1.csv`, `D_taxa_por_uf_principal_s1.csv`, `B_peso_tabela98_s1.csv`, as colunas `s1_*` de `C_03` e `C_06`, a coluna `n_eventos_ge1mi` de G e `E_contagem_recortes.csv`, e contra as saídas desta leitura em `review/adversarial/`. Todos os números novos citados batem com os CSV, entre eles:
- limiares: 6,6%, 6,8%, 6,9%, 7,0%, 7,2% e 7,4%;
- os 564 eventos: 59,0% da glosa, 97,2% no 2º semestre, 69/200/184, 54,1% no bloco 74139, 491 de Seguradora e 70 de Medicina de Grupo;
- pago zero e glosa zero em S1: 853.327 eventos, R$ 7,9 bi, média de R$ 9.306,27;
- tabela 98: 21,2%/16,1% e 50,6%/21,8%; tabela 63: 32,6%/51,7%;
- composição em S1: tabela própria 9,5%, TUSS 22 17,6%, TUSS 20 2,1%, "qualquer dos quatro" 25,9%;
- UFs: RR com 82,5% da glosa num evento e TO com 64,1% (17,2% → 7,1%);
- G: 7 e 8 eventos de R$ 1 mi ou mais; versão por leitos com 44 municípios e 419.079 eventos;
- E: 43, 41 e 31 de 46, e 6 operadoras.

| Item | Situação | Observação |
|---|---|---|
| A1 | resolvido | O Achado 3, o RESUMO l.4, o LIMITES 12, a seção D e a Emenda 3 trazem a faixa de 6,6% a 7,2%, o 12,4% ao lado com o peso dos 564 eventos rotulado como inferência, "S1 não é piso" e a ressalva de seleção pelo desfecho. |
| M1 | resolvido | O título do Achado 2 perdeu a concentração; o par 64,1%/13,1% aparece com a ressalva. |
| M2 | resolvido | A declaração da ANS está no Achado 3, no RESUMO l.3 e no LIMITES 11, com a ressalva da edição anterior. |
| M3 | resolvido | Há "Nota de método" (l.21) e a Emenda 3 declara que R2 e S1 não são pré-registro estrito. |
| M4 | resolvido | S1 está nos itens 1 e 2 (l.143), em A (l.223), no LIMITES 13 e 17 e em `C_03`/`C_06` com colunas `s1_*`. |
| M5 | resolvido | Há linha de aviso de cobertura ao fim dos itens 1–2, 3–4 e 5 e das seções A, B, C, D, E, G e H (16 avisos). |
| M6 | resolvido | RR e TO estão na l.141 e no LIMITES 26, e a classe pública (7 eventos) no Achado 5 e no LIMITES 26. |
| M7 | resolvido no corpo; parcial no RESUMO | Achado 5 reescrito: a ecologia ficou como "resultado secundário e fraco", com Decreto 7.724, "conteúdo sigiloso = SIM" e o rótulo de inferência. O RESUMO l.7 ainda diz só "sem vedação legal específica identificada", sem a ressalva do Decreto 7.724 (baixa). |
| B1 | resolvido | Achado 3, D, RESUMO e Emenda 3. |
| B2 | resolvido | 91,4% (l.271). |
| B3 | resolvido | LIMITES 13, seção A e `E_diferencas_escopo.csv` citam os 47.805 fechados; o cruzamento com valor preestabelecido aparece como não medido. |
| B4 | resolvido | l.209 e LIMITES 26. |
| B5 | resolvido | Achado 2 e Emenda 3. |
| B6 | resolvido | Emenda 3, "Desvios registrados". |
| B7 | resolvido | A legenda F5 traz "(inferência: inclui ambulatorial)". |
| B8 | resolvido | A nota do PDA e o LIMITES 31 falam em "eventos de R$ 1 mi ou mais fora de R2 (inferência)". |
| B9 | resolvido | O art. 6º, I saiu da descrição de vantagem competitiva; a meta de 2027 foi atribuída à base (l.192, 194). |
| B10 | resolvido | l.195 e LIMITES 27. |
| B11 | resolvido | "como a cobrança chega ao TISS; a base não diz quem agrega" (l.249). |

Problema novo: nenhum de gravidade média ou alta. Pendência única: a frase do RESUMO l.7 (M7, baixa).

## Resolução (2026-11-18)

Todos os 19 itens foram tratados (ver "Segunda passada" acima). O único parcial (M7, RESUMO l.7) foi corrigido depois da segunda passada: a linha passou a citar o Decreto 7.724, art. 5º §2º, como dispositivo possível e não invocado, e a marca "conteúdo sigiloso" do inventário do PDA. A faixa de 6,6% a 7,2% e os 564 eventos (59,0%) foram recalculados no recálculo à parte, com R2 próprio: divergência zero (`docs/revisao.md`, Adendo).
