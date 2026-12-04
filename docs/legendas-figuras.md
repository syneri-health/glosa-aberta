# Legendas das figuras

Script: `analysis/30_figuras.py` (`python analise/30_figuras.py`). Todos os números vêm dos CSVs de `results/tables/`. Termos: "principal" = sem eventos com valor informado em escala inválida (R2); "S1" = principal sem eventos com informado ≥ R$ 1 mi (Emendas 1 e 2 de `docs/definicoes.md`). Cobertura do TISS incompleta e variável por operadora em todas.

## F1, `f1_qualidade_escala.png`
- **Título:** Sem os valores extremos, a taxa de glosa em valor fica entre 6,6% e 7,2%; com eles, chega a 12,4% (e 77,1% no dado bruto).
- **Mostra:** taxa de glosa em valor (e em número, como rótulo) em quatro tratamentos: bruto 77,1%; escopo painel 16,8%; principal 12,4%; S1 6,9%. Anotação: 23.902 eventos (0,3%) com item em escala inválida respondem por R$ 438 bi de R$ 458 bi da glosa bruta (95,8%).
- **Acréscimos (leitura adversarial):** 5ª barra = faixa de cortes de valor extremo R$ 250 mil a R$ 5 mi (6,6% a 7,2%; em número 42,0% a 42,1%); a caixa traz 564 eventos ≥ R$ 1 mi com glosa ≥ 99% que somam 59% da glosa do principal; a taxa em número varia menos (42,3% bruto, 46,9% painel, 42,1% principal e S1), mas não é estável em qualquer corte.
- **CSV:** `q5_cenarios_taxa_glosa.csv` (cenários 0, 3, 1, 4); `q2_classes_escala.csv`; `D_limiares_informado.csv` (ano, cortes 250 mil a 5 mi); `D_eventos_ge1mi_glosa99.csv` (linha total).
- **Não se pode concluir:** qual é a taxa "verdadeira"; que o erro de escala seja da operadora ou da ANS (origem não determinável); que a taxa em número seja imune a erro (só se mostra que não varia com esses cortes). Escopo painel inclui também exclusão de preestabelecido e só eventos fechados; não é comparável a taxa principal sem essa ressalva.

## F2, `f2_pago_com_sem_glosa.png`
- **Título:** Eventos pagos com glosa têm valor informado e pago maiores que os pagos sem glosa.
- **Mostra:** eventos com pago > 0, sem glosa × com glosa, principal (cheio) e S1 (hachurado): volume, média e mediana do informado e do pago.
- **CSV:** `B_resumo_executivo.csv` (grupos `pago_sem_glosa`, `pago_com_glosa`).
- **Não se pode concluir:** que a glosa dependa do valor ou do porte do evento (evento maior tem mais itens, mais chance de qualquer glosa); nem a causa da glosa. A média principal é sensível a valores extremos (compare com S1); a mediana quase não muda.

## F3, `f3_taxa_porte_modalidade.png`
- **Título:** A taxa de glosa em valor varia entre portes e modalidades, e cai quando se excluem os eventos de informado ≥ R$ 1 mi.
- **Mostra:** taxa em valor por porte e modalidade da operadora, principal × S1; coluna à direita = taxa em número (principal).
- **CSV:** `B_taxas_glosa.csv` (recortes PORTE e NM_MODALIDADE; linha `total` no rodapé interno).
- **Não se pode concluir:** diferença de desempenho entre operadoras (o TISS aberto não identifica operadora; porte e modalidade são agrupamentos); ranking de modalidades quando a queda principal→S1 for grande (Seguradora: 18,2% → 6,0%) sem considerar a qualidade do valor informado.

## F4, `f4_abc_criterio1.png`
- **Título:** Nas internações com glosa, 4 chaves reúnem 61,0% do valor informado nos itens.
- **Mostra:** curva ABC critério 1 (soma de `VL_ITEM_EVENTO_INFORMADO` por chave tabela+código, itens de eventos com glosa, população principal): 15 maiores chaves, % do valor e % acumulado. Painel inferior: 5 maiores chaves sem tabela própria, pacotes e grupos da tabela 63. Rótulos curtos escritos à mão a partir de `rotulo` do CSV; pacotes (tabela 98) aparecem como "Pacote da operadora (código)".
- **CSV:** `C_02_top50.csv` (curva `c1_com`); `C_04b_top10_entram_saem.csv` (`sem_trat_sem63`); `C_01_classes.csv` (totais).
- **Não se pode concluir:** que o item tenha sido glosado (a glosa está no evento, não no item); que as chaves do topo sejam as que mais geram glosa; o painel inferior não é um "ranking de glosa" nem é comparável em percentual ao superior.

## F5, `f5_tiss_vs_pda057.png`
- **Título:** Por porte e semestre, a taxa do TISS (escopo painel S1) vai de 5,9% a 9,2%; a mediana do PDA 057, de 1,6% a 4,6%.
- **Subtítulo (obrigatório):** Unidades diferentes: TISS = taxa ponderada por valor de eventos de internação; PDA 057 = mediana entre operadoras, guias de todos os tipos segundo a ficha (inferência: inclui ambulatorial). Não são diretamente comparáveis.
- **Mostra:** para Grande, Médio e Pequeno, em 2025-01 (1º sem.) e 2025-02 (2º sem.): taxa em valor do TISS no escopo painel S1 (círculo cheio) e no escopo painel com eventos ≥ R$ 1 mi (círculo vazio; Grande/2º sem. = 25,9%, fora da escala, indicado por seta); mediana entre operadoras do PDA 057 em glosa inicial (quadrado) e final (losango). Valores por linha em texto.
- **CSV:** `E_comparacao.csv` (recorte `porte`; colunas `tiss_taxa_glosa_valor_escopo_painel_s1`, `tiss_taxa_glosa_valor_escopo_painel`, `mediana_inicial`, `mediana_final`). `E_diferencas_escopo.csv` lista as diferenças de definição.
- **Não se pode concluir:** que o TISS "esteja acima" ou "abaixo" do PDA 057 (unidade de análise, agregação, tipo de atendimento e período diferem; não há mediana entre operadoras do lado TISS); qual das duas glosas do PDA (inicial ou final) corresponde a `VL_EVENTO_GLOSA`; que o escopo painel reproduza integralmente a ficha (reembolso, rede própria, fornecimento direto e intermediária não são observáveis). A diferença de Grande/2º sem. entre painel e S1 (25,9% × 7,5%) mostra a sensibilidade a eventos ≥ R$ 1 mi.
