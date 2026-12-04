# Fundamento da omissão de prestador/operadora nos dados abertos TISS (ANS)

Acesso: 18/11/2026. Só leitura de páginas públicas; as cópias locais das páginas não são publicadas, e cada fonte traz a URL.

## Conclusão

1. **A ANS não declara, em nenhum documento que abri, o fundamento específico da omissão do prestador executante (CNES/CNPJ/tipo/natureza jurídica) nem da operadora no conjunto "Procedimentos Hospitalares por UF".** O dicionário descreve a omissão do município (único prestador hospitalar no município/ano), mas não cita norma nem motivo.
2. O que a ANS declara em geral: os dados abertos são tratados para anonimizar dados pessoais e reduzir risco de reidentificação por cruzamento (PDA), e a LGPD motivou "adaptações" no conjunto TISS (notícia ANS). Isso explica o desenho como **inferência**, não como declaração sobre prestador.
3. A omissão é **escolha de desenho do conjunto TISS**: a própria ANS publica CNES + CNPJ + nome do estabelecimento + operadora em outros conjuntos (seção D).
4. Não existe, até onde li, vedação legal à publicação de CNES/CNPJ/natureza jurídica de estabelecimento: prestador pessoa jurídica não é "dado pessoal" na LGPD (art. 5º, I: pessoa natural). O risco real é indireto: reidentificação de beneficiário em município com poucos casos e eventual "vantagem competitiva" (Decreto 7.724, art. 5º, § 2º). Ambos **não declarados pela ANS para este conjunto**.

## A. Declarado pela ANS

**A1. Dicionário do TISS (omissão do município).**
"Para os municípios com atendimento por um único prestador hospitalar durante o ano foi omitida a informação do município, permanecendo apenas a UF do prestador."
URL: https://dadosabertos.ans.gov.br/FTP/PDA/TISS/DICIONARIO/Dicionario_de_variaveis_a_partir_de_2023.ods (campo CD_MUNICIPIO_PRESTADOR). Classe: declarado pela ANS (regra, sem motivo).
O dicionário também lista só PORTE e modalidade da operadora (campos PORTE, CD_MODALIDADE, NM_MODALIDADE); não há campo de registro/razão social da operadora nem de prestador além de UF/município. Não encontrei no dicionário nenhuma palavra "sigilo", "anonimização", "LGPD" ou "omitid" além da linha acima.

**A2. Notícia ANS: LGPD e o conjunto TISS.**
"algumas informações foram adaptadas, melhorando o serviço e atendendo ao cumprimento da Lei Geral de Proteção de Dados (LGPD)."
URL: https://www.gov.br/ans/pt-br/assuntos/noticias/operadoras/ans-faz-alteracoes-nos-dados-abertos-do-padrao-tiss . Classe: declarado pela ANS (genérico; não diz quais campos). Datas na página: 26/10/2021 e 15/10/2019 aparecem como datas; não confirmei qual é a de publicação. Cobre "Procedimentos Ambulatoriais/Hospitalares por UF".

**A3. PDA 2021-2023, premissa de tratamento.**
"Os conjuntos de dados disponibilizados serão tratados para anonimizar dados pessoais, bem como para reduzir o risco de reidentificação de dados pessoais a partir de ataques de ligação dos atributos disponibilizados com dados de outras fontes."
URL: https://www.gov.br/ans/pt-br/arquivos/acesso-a-informacao/perfil-do-setor/dados-abertos/Plano_de_Dados_Abertos_2021_2023_diagramado_verso_revisada_semgov.pdf (seção "Premissas e requisitos de qualidade"). Classe: declarado pela ANS (regra geral do PDA, não específica do TISS). Mesmo documento: a Curadoria deve analisar as bases "a fim de assegurar que não serão divulgadas informações sigilosas, sobretudo aquelas de caráter pessoal".
Este é o texto mais próximo de um fundamento para a omissão de município (reidentificação por ligação). Não nomeia o TISS nem prestador.

**A4. Relatório de monitoramento do PDA (arquivo `Plano_de_Dados_Abertos_2022_rev04.pdf`).**
"foi necessário avaliar possíveis identificações indiretas, por meio de cruzamentos de bases de dados."
URL: https://www.gov.br/ans/pt-br/arquivos/acesso-a-informacao/perfil-do-setor/dados-abertos/Plano_de_Dados_Abertos_2022_rev04.pdf . Classe: declarado pela ANS (genérico; revisão dos conjuntos por causa da LGPD).

**A5. Inventário de dados do PDA 2026-2028.**
Linhas "Padrão TISS: base de lançamentos..." e "base de guias e eventos...": coluna "Possui conteúdo sigiloso?" = SIM; "Painel de dados do TISS (D-TISS)" = NÃO. Disponível em dados.gov.br = NÃO para as bases brutas.
URL: https://www.gov.br/ans/pt-br/acesso-a-informacao/perfil-do-setor/dados-abertos-1/Cpia_de_Inventario_PDA_2026_2028_v2__1_.xlsx . Classe: declarado pela ANS (a base bruta é tratada como sigilosa; o conjunto aberto é derivado). Não diz quais campos nem por quê.

**A6. D-TISS, nota de seleção.**
Exclui operadoras sem completude (razão TISS x DIOPS) e outliers de valor; não fala de sigilo de prestador. Texto da página D-TISS: os dados "garantem transparência e contribuem para a qualidade da atenção em saúde prestada e para a concorrência setorial".
URLs: http://www.ans.gov.br/perfil-do-setor/dados-e-indicadores-do-setor/d-tiss ; http://www.ans.gov.br/images/stories/Materiais_para_pesquisa/Perfil_setor/Dados_e_indicadores_do_setor/tiss/nota-metodologia-selecao-doperadoras-e-base-de-eventos-para-o-dtiss.pdf . Classe: declarado (finalidade de transparência/concorrência: argumento a favor de abrir mais, não contra).

**A7. Notícia ANS (atualização TISS), princípios de dados abertos.**
"Restrições relacionadas à privacidade e segurança são permitidas."
URL: https://www.gov.br/ans/pt-br/assuntos/noticias/operadoras/ans-atualiza-dados-abertos-do-padrao-tiss . Classe: declarado pela ANS (princípio geral; é a única restrição de abertura citada).

## B. Norma legal aplicável (texto lido em planalto.gov.br via chromium headless; curl foi bloqueado)

- **LAI, Lei 12.527/2011, art. 22**: "O disposto nesta Lei não exclui as demais hipóteses legais de sigilo e de segredo de justiça nem as hipóteses de segredo industrial decorrentes da exploração direta de atividade econômica pelo Estado ou por pessoa física ou entidade privada que tenha qualquer vínculo com o poder público." https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12527.htm
- **LAI art. 31, § 3º, II**: consentimento dispensado para "realização de estatísticas e pesquisas científicas de evidente interesse público ou geral, previstos em lei, sendo vedada a identificação da pessoa a que as informações se referirem". Mesma URL. Protege pessoa natural.
- **LAI art. 10**: "Qualquer interessado poderá apresentar pedido de acesso a informações aos órgãos e entidades..." (canal da seção F).
- **Decreto 7.724/2012, art. 5º, § 2º**: "Não se sujeitam ao disposto neste Decreto as informações relativas à atividade empresarial de pessoas físicas ou jurídicas de direito privado obtidas pelo Banco Central do Brasil, pelas agências reguladoras ... no exercício de atividade de controle, regulação e supervisão da atividade econômica cuja divulgação possa representar vantagem competitiva a outros agentes econômicos." https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2012/decreto/d7724.htm . É o dispositivo que melhor sustentaria sigilo concorrencial de operadora/prestador. A ANS não o citou para o TISS.
- **Decreto 7.724, art. 6º, I**: acesso não se aplica a "hipóteses de sigilo previstas na legislação, como fiscal, bancário, ... comercial, profissional, industrial". **Art. 13, III**: não atende pedidos que "exijam trabalhos adicionais de análise, interpretação ou consolidação de dados" (risco de resposta negativa a pedido de cruzamento sob medida).
- **LGPD, Lei 13.709/2018**: art. 5º, I (dado pessoal = pessoa natural identificada ou identificável); art. 5º, II (dado referente à saúde é sensível); art. 12 ("dados anonimizados não serão considerados dados pessoais..., salvo quando ... com esforços razoáveis, puder ser revertido"); art. 13 (estudos em saúde pública por órgão de pesquisa, com anonimização ou pseudonimização). https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm . Aplica-se ao beneficiário, não a CNPJ/CNES de hospital.
- **RN ANS 501/2022 (Padrão TISS), art. 21**: "As operadoras ... deverão manter protegidas as informações assistenciais oriundas do Padrão TISS, quando acompanhadas de dados que possibilitem a sua individualização, não podendo as mesmas ser divulgadas ou fornecidas a terceiros." Art. 14: componente de segurança e privacidade "visa assegurar o direito individual ao sigilo, à privacidade e à confidencialidade dos dados de atenção à saúde". Fonte consultada: reprodução LegisWeb (secundária), https://www.legisweb.com.br/legislacao/?id=429817 ; não abri o texto no site da ANS. Obriga as operadoras (individualização do beneficiário), não restringe a ANS quanto a dado de prestador.
- **Lei 9.656/1998, art. 20** (operadoras fornecem à ANS "todas as informações e estatísticas relativas às suas atividades") e **Lei 9.961/2000, art. 4º, XXXI** (ANS requisita informações das operadoras): base do envio, nada sobre sigilo de divulgação. Li só trechos; não localizei nesses diplomas dispositivo de sigilo sobre dados de operadoras/prestadores para divulgação pela ANS (a única menção a sigilo em 9.656 é de diretores fiscais em liquidação).
- **Lei 9.279/1996, art. 195, XI** (concorrência desleal por divulgar informações confidenciais "a que teve acesso mediante relação contratual ou empregatícia"). Correção ao roteiro: o inciso **XIV** trata de dados de testes para aprovar produtos (não se aplica). O XI é de aplicação remota (particular que abusa de segredo), não vincula a ANS.
- **Lei 6.404**: não consultei.

## C. Inferência (não declarado pela ANS)

- Omitir município quando há único prestador hospitalar é técnica de supressão de célula pequena (k-anonimato): com um só hospital, município identifica o prestador e permite ligação com CNES. Coerente com A3, mas a ANS não escreve isso para o TISS.
- Omitir operadora/prestador evitaria expor dados comerciais individuais (preço pago por hospital/operadora, glosa) e a reidentificação de beneficiário por ligação. Candidatos: Decreto 7.724 art. 5º § 2º e art. 6º I (concorrência), LGPD art. 12 (reidentificação). Nenhum citado pela ANS aqui.
- Tipo de estabelecimento (classificação CNES) e natureza jurídica: **não encontrei impedimento normativo específico**. Como agrupam muitos prestadores, o risco de reidentificação seria baixo, mas o risco acumula se cruzar com município+mês+procedimento (célula pequena). Decisão técnica e de risco da ANS, a confirmar com ela.

## D. Outros conjuntos da ANS que identificam prestador/operadora (o desenho é escolha)

- **Produtos e Prestadores Hospitalares** (PDA 037, dicionário de 24/04/2023): REGISTRO_OPERADORA, NO_RAZAO, CD_CNPJ_ESTB_SAUDE, CD_CNES, NM_ESTABELECIMENTO_SAUDE, DE_CLAS_ESTB_SAUDE (Assistência Hospitalar / Serviços de Alta Complexidade / Demais / Não informado), DE_TIPO_PRESTADOR (Próprio/Contratualizado), município e UF. https://dadosabertos.ans.gov.br/FTP/PDA/produtos_e_prestadores_hospitalares/dicionario-pda-037-produtos_prestadores_hospitalares.ods (pasta modificada em 09/11/2026).
- **Operadoras e Prestadores Não Hospitalares** (dicionário de 20/03/2023): CD_OPERADORA, CD_CNPJ_ESTB_SAUDE, CD_CNES, DE_CLAS_ESTB_SAUDE. https://dadosabertos.ans.gov.br/FTP/PDA/operadoras_e_prestadores_nao_hospitalares/dicionario_operadoras_prestadores_nao_hospitalares.ods
- **Painel de Indicadores de Glosa (PDA 057)** (dicionário 15/10/2025): REGISTRO_OPERADORA e razão social da operadora, com % de glosa inicial/final e tempo de pagamento por semestre. https://dadosabertos.ans.gov.br/FTP/PDA/painel_de_glosas-057/dicionario-pda-057-indicadores_de_glosa.ods
- Observação: o vínculo hospital x operadora (rede) é público. Não há chave comum com o TISS (que não traz CNES nem registro de operadora), então não permite recuperar o prestador de cada evento.
- Não abri QUALISS nem Prestadores Acreditados (apenas vi as pastas na listagem do PDA).

## E. Conjuntos de dados do TISS na própria ANS: nada sobre prestador

Dados.gov.br, "Procedimentos Hospitalares por UF": "Esses procedimentos são obtidos dos dados enviados pelas operadoras ... no âmbito do Padrão ... TISS" (sem nota de anonimização). Banner: "DADOS DE 2025 EM MANUTENÇÃO" por inconsistências financeiras de algumas operadoras (VL_ITEM_EVENTO_INFORMADO). https://dados.gov.br/dados/conjuntos-dados/procedimentos-hospitalares-por-uf (página renderizada via chromium).

## F. Canal para pedir inclusão

- **PDA da ANS 2026-2028** (página): há "Cronograma de Abertura de Bases" com contato `dadosabertos@ans.gov.br` por base; "Dados Consolidados do TISS", GPIND/DIDES, publicação semestral, meta **31/05/2027**. Mesma página: previsão de "consulta pública para subsidiar as priorizações de abertura de dados". https://www.gov.br/ans/pt-br/acesso-a-informacao/perfil-do-setor/dados-abertos-1/dados-abertos . Classe: declarado pela ANS. Abrir pedido de campo novo (tipo de estabelecimento, natureza jurídica) por esse e-mail ou na consulta pública é o caminho mais aderente.
- **LAI art. 10**: pedido de acesso pelo Fala.BR. Não abri o Fala.BR; indico só pelo artigo. Risco: Decreto 7.724 art. 13, III e art. 5º § 2º podem fundamentar negativa; justificar finalidade de pesquisa e pedir informação agregada por categoria (sem CNES/CNPJ).

## G. O que NÃO encontrei / não verifiquei

- Nenhum documento da ANS que explique por que o TISS aberto omite operadora e prestador, nem a regra de supressão (limiar, "único prestador").
- PDA 2026-2028 completo (`PDA_2026_2028.pdf`): PDF só imagem (37 pp.), sem OCR disponível; **não li**. Pode conter trecho sobre anonimização.
- Plano 2024-2026, Relatório de Monitoramento 2024-2026, Lei 6.404, RN 501 no site da ANS, Fala.BR e QUALISS: não abertos.
- Nenhum RIPD/parecer de LGPD do TISS aberto.
- Planalto bloqueia curl (reset de conexão); textos legais lidos por chromium headless, na versão atual do site.
