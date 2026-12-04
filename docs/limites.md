# Limites do estudo e riscos de leitura

O que a base não permite medir, e como não ler os números. Vale para todo o `docs/relatorio.md`. Em todo resultado nacional (cada bloco do relatório repete o aviso): a cobertura do TISS aberto é incompleta e varia por operadora; nenhum número é estimativa nacional de glosa, de perda ou de desempenho.

## 1. O que a base não tem

1. **Sem operadora.** O CONS traz só porte (grande, médio, pequeno, sem beneficiários) e modalidade. Não há registro ANS nem nome. Não existe análise por operadora, e porte e modalidade não são operadoras.
2. **Sem prestador.** Não há CNES, CNPJ, tipo de estabelecimento, natureza jurídica nem nome do prestador. Só `CD_MUNICIPIO_PRESTADOR` e `UF_PRESTADOR`; o município é omitido quando houve um único prestador hospitalar nele no ano (3.159 linhas no CONS com município vazio; 3.158 eventos na população principal). Não há análise por hospital. O fundamento da omissão não é declarado pela ANS (`docs/fundamento.md`).
3. **Sem motivo de glosa.** A ANS declara na ficha do PDA 057 que não recebe os motivos das glosas. Não se separa glosa técnica, administrativa ou contratual.
4. **Glosa só no evento.** O DET não tem glosa por item. Não há como dizer qual procedimento foi glosado; a curva ABC por glosa é impossível. A curva feita mede onde está o valor cobrado nos eventos com e sem glosa.
5. **Inicial ou final não declarado.** O dicionário do TISS não diz se `VL_EVENTO_GLOSA` é a glosa inicial ou a final, nem se considera recurso. Qualquer comparação com o PDA 057 (que publica as duas) é feita com as duas.
6. **Sem origem da guia.** Não há campo que identifique reembolso, rede própria, fornecimento direto ou operadora intermediária. O escopo painel só reproduz o valor preestabelecido e o critério de evento fechado (`E_diferencas_escopo.csv`).
7. **Sem peso de beneficiários nem de internações por prestador.** Não há denominador de população exposta; as taxas são sobre os eventos enviados.

## 2. Cobertura e republicação

8. **Cobertura incompleta e variável.** O TISS depende do envio de cada operadora e a completude não é observável na base. A taxa de glosa de 2025 é a dos eventos presentes, não a do mercado.
9. **Dado republicado pode mudar.** Os arquivos desta análise têm data de servidor de 09/11/2026 e o dicionário de 11/11/2026. A edição anterior (22/10/2026) não tinha os campos de valor do evento. Uma nova republicação pode alterar números; comparar `last_modified` e SHA-256 no `manifest/MANIFESTO.csv`.
10. **Aviso da própria ANS e dado que pode mudar.** A página do conjunto "Procedimentos Hospitalares por UF" no dados.gov.br traz o banner "DADOS DE 2025 EM MANUTENÇÃO" por inconsistências financeiras de algumas operadoras (`docs/fundamento.md`, item E). O próprio estado do conjunto indica que os dados de 2025 podem ser corrigidos e republicados.

## 3. Qualidade do valor informado

11. **Erro de escala (R2) e declaração da ANS.** 23.902 eventos (0,3%) têm ao menos um item com valor informado cerca de 1.000 vezes o pago; somam R$ 438,9 bi de informado e R$ 438,4 bi de glosa, contra R$ 593,5 bi e R$ 457,6 bi no total. No fórum do conjunto no dados.gov.br (05/08/2026), a ANS declarou inconsistências em parte das informações financeiras enviadas por algumas operadoras relativas a 2025, observadas em `VL_ITEM_EVENTO_INFORMADO`, e sugeriu excluir valores fora do padrão (fórum do conjunto "Procedimentos Hospitalares por UF" no dados.gov.br, https://dados.gov.br/dados/conjuntos-dados/procedimentos-hospitalares-por-uf). A resposta se refere à edição anterior (liberação de 18/06/2026), não à de 09/11/2026 usada aqui. Inferência: o padrão relatado coincide com o medido; a origem de cada evento não é determinável nesta base. Os eventos R2 foram retirados, não corrigidos, e a regra pode deixar passar erros que não têm razão exata de 1.000 (`q1_razao_item_inf_pago.csv`).
12. **Eventos de R$ 1 milhão ou mais e faixa de sensibilidade.** Restam 4.984 eventos com informado de R$ 1 milhão ou mais sem o sinal de R2 (R$ 46,7 bi de informado, R$ 11,7 bi de glosa). Parte é plausível (internações longas) e parte não (permanência de 1 dia com informado de R$ 8,7 mi e pago de R$ 1 mil; R$ 33,8 bi em itens com pago zero). Entre eles, 564 eventos com glosa de 99% ou mais somam 59,0% da glosa do principal, 97,2% deles no segundo semestre e 54,1% no bloco de ID 74139, com perfil compatível com o erro de escala (inferência; `D_eventos_ge1mi_glosa99.csv`). **A taxa em valor é lida como faixa de sensibilidade a cortes de valor extremo: 6,6% a 7,2% para limiares de R$ 250 mil a R$ 5 mi (`D_limiares_informado.csv`), com S1 (R$ 1 mi, 6,9%) como referência e o 12,4% sem corte sempre ao lado.** S1 não é piso (no 1º semestre fica acima do principal, 7,7% contra 6,6%). A faixa não é a taxa verdadeira: o corte por valor retira também eventos plausíveis. A taxa em número (42,1%) é igual no principal e em S1, mas não em todos os cortes (30,6% com glosa de pelo menos 1% do informado).
    **S1 e Emenda 3 não são pré-registro.** S1 foi definido depois de medir a qualidade do dado e de ver as taxas (Emendas 1 e 3); a estabilidade entre limiares é a mitigação, não uma prova de que a escolha foi neutra.
13. **Pago zero e glosa zero.** 854.408 eventos (10,7% da população principal) têm pago zero e glosa zero, com R$ 20,6 bi de informado no principal; em S1 são 853.327 eventos e R$ 7,9 bi (`D_pago0_glosa0_s1.csv`), porque 1.081 eventos de R$ 1 mi ou mais carregam a diferença. Pode ser cobrança ainda não processada, rede própria com rateio ou valor preestabelecido; a base não distingue. Desses eventos, 47.805 são fechados (informado de até R$ 1) e os demais não são fechados (`A_cascata_total.csv`); os não fechados ficam fora do escopo painel; o cruzamento com valor preestabelecido não foi medido.
14. **Eventos não fechados.** Na população principal, 79,4% dos eventos são fechados (pago mais glosa de pelo menos informado menos R$ 1); os demais não. Informado, pago e glosa não fecham em nenhum dos dois sentidos: a glosa corresponde a 29,0% da diferença entre informado e pago (35,4% em S1). **Informado menos pago não é glosa e não deve ser lido como tal.**
15. **Anomalias aritméticas.** Na população principal: 1.838 eventos com glosa maior que o informado; 312.798 com pago maior que o informado; 21.453 com pago maior que 2 vezes o informado; 46.432 com informado zero (e glosa positiva em 118 deles). Não foram corrigidos; entram nas taxas.
16. **DET sem valor e DET duplicado.** 2.618.714 linhas do DET (528.344 eventos) têm valores nulos e ficam fora das somas da curva ABC. O DET tem 374.909 linhas excedentes idênticas a outra; não foram removidas (poderiam ser itens legítimos repetidos). A soma do informado dos itens difere da do evento em 0,77% dos eventos, e a curva ABC usa o informado do DET (R$ 154,8 bi) e não o do CONS (R$ 154,6 bi).

## 4. Leitura da curva ABC

17. **Pacotes e tabela própria.** Itens da tabela 98 (pacotes de operadora) e da tabela 00 (código criado pela operadora) não identificam procedimento. A tabela 98 pesa 21,2% (principal) e 16,1% (S1) do valor nos eventos com glosa, e 50,6% (principal) e 21,8% (S1) nos eventos sem glosa (`B_peso_tabela98_s1.csv`, `C_06_por_tabela.csv`); a tabela própria, 7,7% e 9,5% nos eventos com glosa. Itens com `IND_PACOTE = 1` valem o pacote, não o item.
18. **Tabela 63 consolidada.** 54,5% do valor está em 31 grupos da tabela 63 (diárias, taxas e gases; materiais e OPME; medicamentos), que não informam o item cobrado. A curva "de procedimentos" só começa a ter procedimento identificável a partir do 6º posto.
19. **Critério 2 não é glosa.** A diferença entre informado e pago do item pode refletir tabela, negociação, quantidade ou pacote. Itens com pago zero ficam fora.
20. **Todo item de evento com glosa conta.** No critério 1, um evento com glosa de poucos reais põe todos os seus itens na curva "com glosa". A sensibilidade com glosa de 1% ou mais reduz a classe A de 125 para 61 chaves.
21. **Rótulo.** O nome do procedimento vem da TUSS versão 202609, não da versão vigente em 2025; códigos podem ter mudado de nome. Os rótulos não entram em cálculo.

## 5. Item 5: tipo de estabelecimento e natureza jurídica

22. **Impossível no nível do prestador.** Ver item 2 acima. O que se fez é uma análise **ecológica**: cada evento herda o perfil CNES dos hospitais do município do prestador.
23. **A taxa é do município, não do hospital.** Uma taxa de "predominante sem fins lucrativos" é a dos eventos ocorridos em municípios onde 2/3 ou mais dos hospitais do CNES têm essa natureza. O evento pode ter ocorrido em qualquer estabelecimento do município, inclusive não hospitalar (o CONS só exige a guia de resumo de internação). Nada disso permite falar de hospitais públicos, empresariais ou filantrópicos.
24. **Defasagem de CNES 202609.** O cadastro é de setembro de 2026; os eventos são de 2025. Abertura, fechamento e mudança de natureza no intervalo não foram tratados. O campo `LEITHOSP` do ST é indicador 0 ou 1, por isso os leitos vêm do LT.
25. **Contagem CNES não é contagem TISS.** 832 municípios com um único hospital no CNES aparecem no TISS com município informado, embora a ANS omita o município com um único prestador hospitalar. Inferência: o TISS conta prestadores de qualquer tipo; a contagem de hospitais do CNES descreve o município, não os executantes.
26. **Classes pequenas e extremos movidos por poucos eventos.** A classe pública tem 12 municípios e 22.603 eventos, e sua taxa cai de 24,2% para 7,3% com a saída de 7 eventos de R$ 1 mi ou mais; a sem fins lucrativos tem 8 desses eventos. Em RR, 1 evento de R$ 1 mi ou mais responde por 82,5% da glosa da UF (46,7% principal, 13,3% S1); em TO, 9 eventos, e o maior responde por 64,1% da glosa da UF (`D_taxa_por_uf_principal_s1.csv`). A classe "só especializados" não tem município com 4 ou mais hospitais e não existe como classe; o agregado (1.182 municípios, 706.930 eventos) é a soma das classes 1 e 2 a 3 da contagem de hospitais. Por regra de publicação não há linha por município; a lista por município não é publicada neste repositório.
27. **Fundamento da omissão.** Sem vedação legal específica identificada para tipo e natureza jurídica; a ANS não declara o motivo. O Decreto 7.724/2012, art. 5º, § 2º, poderia sustentar sigilo concorrencial, mas não foi invocado pela ANS; o inventário do PDA 2026-2028 marca a base bruta do TISS como "conteúdo sigiloso = SIM", sem detalhar campos. "Escolha de desenho e de risco da ANS" é inferência a confirmar com ela. A análise do fundamento tem lacunas: PDA 2026-2028 em PDF imagem não lido, RN 501/2022 lida em reprodução secundária, Fala.BR e QUALISS não abertos, sem parecer de LGPD do TISS aberto, Plano 2024-2026 e Relatório de Monitoramento 2024-2026 não abertos, Lei 6.404 não consultada, Leis 9.656 e 9.961 lidas só em trechos.

## 6. Comparação com o PDA 057

28. **PDA 057 sem denominador.** Publica só o percentual por operadora e semestre, sem numerador nem denominador; só se calculam mediana e média simples entre operadoras. O TISS aberto não identifica operadora, então só há taxa ponderada em valor do lado TISS. As duas medidas têm unidades diferentes.
29. **Escopo diferente.** O PDA usa guias (de todos os tipos, segundo a ficha, que não restringe a hospitalar: inferência pela ausência de filtro); o TISS aberto desta análise usa eventos de internação. "Fechado" foi aplicado ao evento, não à guia. O período do PDA ("2025-01" e "2025-02") foi lido como os dois semestres de 2025, e a ficha não define a data de referência da glosa.
30. **Mapeamento parcial.** O porte "Não Informado" do PDA não tem equivalente no TISS, e "SEM BENEFICIÁRIOS" do TISS não tem equivalente no PDA.
31. **Resultado não valida nem refuta.** No segundo semestre, o escopo painel do TISS (23,0%) depende de eventos de R$ 1 milhão ou mais fora de R2 (7,2% com S1; inferência de que têm o perfil dos 564 eventos do item 12). O TISS (escopo painel) fica acima da mediana inicial do PDA em 43 de 46 recortes e, com S1, em 41 de 46; a distância diminui em 31 de 46 (`E_contagem_recortes.csv`). Em recortes com 2 operadoras no PDA, a mediana é pouco informativa.

## 7. Análises não feitas

32. **Análise F (ambulatorial) não foi executada.** Era opcional e exigiria novo download e engenharia. Nenhuma conclusão deste estudo vale para o TISS ambulatorial.
33. **Dimensões não exploradas.** Faixa etária, sexo, município do beneficiário, tempo de permanência, UTI, CID secundário e plano não foram analisados. Não há série além de 2025.
34. **Sem teste estatístico.** Não há intervalo de confiança nem teste de hipótese; as diferenças entre grupos são descritivas. Sobre dados de cobertura incompleta, um intervalo não mediria o erro principal.

35. **Desvios sem emenda própria.** Leitos de G por `QT_EXIST` do LT (e não `LEITHOSP`); regime de internação acrescentado a H; o critério de glosa de 1% em D inclui 118 eventos com informado menor ou igual a zero e glosa positiva que C não inclui (2.445.774 contra 2.445.656 eventos). Registrados na Emenda 3.

## 8. Como não ler

- Não ler a taxa em valor como "o hospital perde X% da receita": o denominador é o informado, que tem erros de escala, e a cobertura é parcial.
- Não ler "pago sem glosa" como "cobrança aceita integralmente": a base não diz se o pago cobre o informado (só 79,4% dos eventos são fechados).
- Não ler a curva ABC como ranking de glosa.
- Não ler porte, modalidade ou UF como desempenho de operadoras ou hospitais.
- Não comparar o resultado em valor sem olhar o par principal e S1 e a faixa de sensibilidade de 6,6% a 7,2%; não citar 12,4% sem o aviso dos 564 eventos.
- Não ler S1 como pré-registro nem como piso.
- Não usar os números para estimar perda nacional, motivo de glosa ou eficácia de qualquer produto.
