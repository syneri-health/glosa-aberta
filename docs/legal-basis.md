# Basis for the omission of provider/health plan operator in the TISS open data (ANS)

*English translation of [`fundamento.md`](fundamento.md). If the two differ, the Portuguese version prevails.*

Accessed: 18/11/2026. Read-only access to public pages; the local copies of the pages are not published, and each source carries its URL.

## Conclusion

1. **In no document I opened does the ANS state the specific basis for omitting the performing provider (CNES/CNPJ/type/legal nature) or the health plan operator in the "Procedimentos Hospitalares por UF" dataset.** The dictionary describes the omission of the municipality (sole hospital provider in the municipality/year), but cites neither a rule nor a reason.
2. What the ANS does state in general: the open data are processed to anonymize personal data and to reduce the risk of re-identification by linkage (PDA), and the LGPD motivated "adaptations" in the TISS dataset (ANS news item). This explains the design as an **inference**, not as a statement about providers.
3. The omission is a **design choice of the TISS dataset**: the ANS itself publishes CNES + CNPJ + establishment name + health plan operator in other datasets (section D).
4. As far as I read, there is no legal prohibition on publishing the CNES/CNPJ/legal nature of an establishment: a provider that is a legal entity is not "personal data" under the LGPD (art. 5º, I: natural person). The real risk is indirect: re-identification of a beneficiary in a municipality with few cases and possible "competitive advantage" (Decreto 7.724, art. 5º, § 2º). Both are **not stated by the ANS for this dataset**.

## A. Stated by the ANS

**A1. TISS dictionary (omission of the municipality).**
"For municipalities with care by a single hospital provider during the year, the municipality information was omitted, leaving only the provider's UF." ("Para os municípios com atendimento por um único prestador hospitalar durante o ano foi omitida a informação do município, permanecendo apenas a UF do prestador.")
URL: https://dadosabertos.ans.gov.br/FTP/PDA/TISS/DICIONARIO/Dicionario_de_variaveis_a_partir_de_2023.ods (field CD_MUNICIPIO_PRESTADOR). Class: stated by the ANS (rule, without reason).
The dictionary also lists only PORTE and modality of the health plan operator (fields PORTE, CD_MODALIDADE, NM_MODALIDADE); there is no registration/legal name field for the health plan operator, nor for the provider beyond UF/municipality. I found in the dictionary no occurrence of the words "sigilo", "anonimização", "LGPD" or "omitid" other than the line above.

**A2. ANS news item: LGPD and the TISS dataset.**
"some information was adapted, improving the service and complying with the Lei Geral de Proteção de Dados (LGPD)." ("algumas informações foram adaptadas, melhorando o serviço e atendendo ao cumprimento da Lei Geral de Proteção de Dados (LGPD).")
URL: https://www.gov.br/ans/pt-br/assuntos/noticias/operadoras/ans-faz-alteracoes-nos-dados-abertos-do-padrao-tiss . Class: stated by the ANS (generic; does not say which fields). Dates on the page: 26/10/2021 and 15/10/2019 appear as dates; I did not confirm which is the publication date. Covers "Procedimentos Ambulatoriais/Hospitalares por UF".

**A3. PDA 2021-2023, processing premise.**
"The datasets made available will be processed to anonymize personal data, as well as to reduce the risk of re-identification of personal data from linkage attacks between the attributes made available and data from other sources." ("Os conjuntos de dados disponibilizados serão tratados para anonimizar dados pessoais, bem como para reduzir o risco de reidentificação de dados pessoais a partir de ataques de ligação dos atributos disponibilizados com dados de outras fontes.")
URL: https://www.gov.br/ans/pt-br/arquivos/acesso-a-informacao/perfil-do-setor/dados-abertos/Plano_de_Dados_Abertos_2021_2023_diagramado_verso_revisada_semgov.pdf (section "Premissas e requisitos de qualidade"). Class: stated by the ANS (general PDA rule, not specific to TISS). Same document: the Curation must analyze the datasets "in order to ensure that confidential information will not be disclosed, especially that of a personal nature" ("a fim de assegurar que não serão divulgadas informações sigilosas, sobretudo aquelas de caráter pessoal").
This is the text closest to a basis for the omission of the municipality (re-identification by linkage). It names neither TISS nor providers.

**A4. PDA monitoring report (file `Plano_de_Dados_Abertos_2022_rev04.pdf`).**
"it was necessary to assess possible indirect identifications, through cross-referencing of databases." ("foi necessário avaliar possíveis identificações indiretas, por meio de cruzamentos de bases de dados.")
URL: https://www.gov.br/ans/pt-br/arquivos/acesso-a-informacao/perfil-do-setor/dados-abertos/Plano_de_Dados_Abertos_2022_rev04.pdf . Class: stated by the ANS (generic; review of the datasets because of the LGPD).

**A5. PDA 2026-2028 data inventory.**
Lines "Padrão TISS: base de lançamentos..." and "base de guias e eventos...": column "Possui conteúdo sigiloso?" = SIM; "Painel de dados do TISS (D-TISS)" = NÃO. Available on dados.gov.br = NÃO for the raw datasets.
URL: https://www.gov.br/ans/pt-br/acesso-a-informacao/perfil-do-setor/dados-abertos-1/Cpia_de_Inventario_PDA_2026_2028_v2__1_.xlsx . Class: stated by the ANS (the raw dataset is treated as confidential; the open dataset is derived). It does not say which fields or why.

**A6. D-TISS, selection note.**
Excludes health plan operators without completeness (TISS x DIOPS ratio) and value outliers; it does not mention provider confidentiality. Text of the D-TISS page: the data "guarantee transparency and contribute to the quality of the health care provided and to sector competition" ("garantem transparência e contribuem para a qualidade da atenção em saúde prestada e para a concorrência setorial").
URLs: http://www.ans.gov.br/perfil-do-setor/dados-e-indicadores-do-setor/d-tiss ; http://www.ans.gov.br/images/stories/Materiais_para_pesquisa/Perfil_setor/Dados_e_indicadores_do_setor/tiss/nota-metodologia-selecao-doperadoras-e-base-de-eventos-para-o-dtiss.pdf . Class: stated (purpose of transparency/competition: an argument in favor of opening more, not against).

**A7. ANS news item (TISS update), open data principles.**
"Restrictions related to privacy and security are permitted." ("Restrições relacionadas à privacidade e segurança são permitidas.")
URL: https://www.gov.br/ans/pt-br/assuntos/noticias/operadoras/ans-atualiza-dados-abertos-do-padrao-tiss . Class: stated by the ANS (general principle; it is the only restriction on openness cited).

## B. Applicable legal rules (text read on planalto.gov.br via headless chromium; curl was blocked)

- **LAI, Lei 12.527/2011, art. 22**: "The provisions of this Law do not exclude the other legal cases of secrecy and judicial secrecy, nor the cases of industrial secrecy arising from the direct exploitation of economic activity by the State or by an individual or private entity that has any link with the public authorities." ("O disposto nesta Lei não exclui as demais hipóteses legais de sigilo e de segredo de justiça nem as hipóteses de segredo industrial decorrentes da exploração direta de atividade econômica pelo Estado ou por pessoa física ou entidade privada que tenha qualquer vínculo com o poder público.") https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2011/lei/l12527.htm
- **LAI art. 31, § 3º, II**: consent is waived for "carrying out statistics and scientific research of evident public or general interest, provided for by law, with identification of the person to whom the information refers being prohibited" ("realização de estatísticas e pesquisas científicas de evidente interesse público ou geral, previstos em lei, sendo vedada a identificação da pessoa a que as informações se referirem"). Same URL. Protects the natural person.
- **LAI art. 10**: "Any interested party may submit a request for access to information to the bodies and entities..." ("Qualquer interessado poderá apresentar pedido de acesso a informações aos órgãos e entidades...") (channel in section F).
- **Decreto 7.724/2012, art. 5º, § 2º**: "The provisions of this Decree do not apply to information on the business activity of individuals or legal entities governed by private law obtained by the Banco Central do Brasil, by the regulatory agencies ... in the exercise of control, regulation and supervision of economic activity whose disclosure may represent a competitive advantage to other economic agents." ("Não se sujeitam ao disposto neste Decreto as informações relativas à atividade empresarial de pessoas físicas ou jurídicas de direito privado obtidas pelo Banco Central do Brasil, pelas agências reguladoras ... no exercício de atividade de controle, regulação e supervisão da atividade econômica cuja divulgação possa representar vantagem competitiva a outros agentes econômicos.") https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2012/decreto/d7724.htm . This is the provision that would best support competitive confidentiality for health plan operators/providers. The ANS did not cite it for TISS.
- **Decreto 7.724, art. 6º, I**: access does not apply to "cases of secrecy provided for in legislation, such as tax, banking, ... commercial, professional, industrial" ("hipóteses de sigilo previstas na legislação, como fiscal, bancário, ... comercial, profissional, industrial"). **Art. 13, III**: does not fulfill requests that "require additional work of analysis, interpretation or consolidation of data" ("exijam trabalhos adicionais de análise, interpretação ou consolidação de dados") (risk of a negative response to a request for a tailor-made cross-reference).
- **LGPD, Lei 13.709/2018**: art. 5º, I (personal data = identified or identifiable natural person); art. 5º, II (health-related data is sensitive); art. 12 ("anonymized data will not be considered personal data..., except when ... with reasonable efforts, it can be reversed" / "dados anonimizados não serão considerados dados pessoais..., salvo quando ... com esforços razoáveis, puder ser revertido"); art. 13 (public health studies by a research body, with anonymization or pseudonymization). https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm . Applies to the beneficiary, not to a hospital's CNPJ/CNES.
- **RN ANS 501/2022 (Padrão TISS), art. 21**: "Health plan operators ... must keep protected the care information originating from the Padrão TISS, when accompanied by data that allow their individualization, and it may not be disclosed or provided to third parties." ("As operadoras ... deverão manter protegidas as informações assistenciais oriundas do Padrão TISS, quando acompanhadas de dados que possibilitem a sua individualização, não podendo as mesmas ser divulgadas ou fornecidas a terceiros.") Art. 14: the security and privacy component "aims to ensure the individual right to secrecy, privacy and confidentiality of health care data" ("visa assegurar o direito individual ao sigilo, à privacidade e à confidencialidade dos dados de atenção à saúde"). Source consulted: LegisWeb reproduction (secondary), https://www.legisweb.com.br/legislacao/?id=429817 ; I did not open the text on the ANS website. It binds the health plan operators (individualization of the beneficiary); it does not restrict the ANS regarding provider data.
- **Lei 9.656/1998, art. 20** (health plan operators provide the ANS with "all information and statistics related to their activities" / "todas as informações e estatísticas relativas às suas atividades") and **Lei 9.961/2000, art. 4º, XXXI** (ANS requests information from health plan operators): basis for the submission, nothing on confidentiality of disclosure. I read only excerpts; I did not locate in these statutes a confidentiality provision on data of health plan operators/providers for disclosure by the ANS (the only mention of secrecy in 9.656 concerns fiscal directors in liquidation).
- **Lei 9.279/1996, art. 195, XI** (unfair competition by disclosing confidential information "to which one had access through a contractual or employment relationship" / "a que teve acesso mediante relação contratual ou empregatícia"). Correction to the outline: item **XIV** deals with test data for approving products (does not apply). XI has only remote application (a private party abusing a secret), and does not bind the ANS.
- **Lei 6.404**: not consulted.

## C. Inference (not stated by the ANS)

- Omitting the municipality when there is a single hospital provider is a small-cell suppression technique (k-anonymity): with a single hospital, the municipality identifies the provider and allows linkage with CNES. Consistent with A3, but the ANS does not write this for TISS.
- Omitting the health plan operator/provider would avoid exposing individual commercial data (price paid per hospital/health plan operator, claim denials) and the re-identification of a beneficiary by linkage. Candidates: Decreto 7.724 art. 5º § 2º and art. 6º I (competition), LGPD art. 12 (re-identification). None cited by the ANS here.
- Type of establishment (CNES classification) and legal nature: **I found no specific normative impediment**. Since they group many providers, the re-identification risk would be low, but the risk accumulates if crossed with municipality+month+procedure (small cell). A technical and risk decision of the ANS, to be confirmed with it.

## D. Other ANS datasets that identify provider/health plan operator (the design is a choice)

- **Produtos e Prestadores Hospitalares** (PDA 037, dictionary of 24/04/2023): REGISTRO_OPERADORA, NO_RAZAO, CD_CNPJ_ESTB_SAUDE, CD_CNES, NM_ESTABELECIMENTO_SAUDE, DE_CLAS_ESTB_SAUDE (Assistência Hospitalar / Serviços de Alta Complexidade / Demais / Não informado), DE_TIPO_PRESTADOR (Próprio/Contratualizado), municipality and UF. https://dadosabertos.ans.gov.br/FTP/PDA/produtos_e_prestadores_hospitalares/dicionario-pda-037-produtos_prestadores_hospitalares.ods (folder modified on 09/11/2026).
- **Operadoras e Prestadores Não Hospitalares** (dictionary of 20/03/2023): CD_OPERADORA, CD_CNPJ_ESTB_SAUDE, CD_CNES, DE_CLAS_ESTB_SAUDE. https://dadosabertos.ans.gov.br/FTP/PDA/operadoras_e_prestadores_nao_hospitalares/dicionario_operadoras_prestadores_nao_hospitalares.ods
- **Painel de Indicadores de Glosa (PDA 057)** (dictionary 15/10/2025): REGISTRO_OPERADORA and legal name of the health plan operator, with initial/final claim denial % and payment time by half-year. https://dadosabertos.ans.gov.br/FTP/PDA/painel_de_glosas-057/dicionario-pda-057-indicadores_de_glosa.ods
- Note: the hospital x health plan operator link (network) is public. There is no common key with TISS (which carries neither CNES nor health plan operator registration), so it does not allow recovering the provider of each event.
- I did not open QUALISS or Prestadores Acreditados (I only saw the folders in the PDA listing).

## E. TISS datasets at the ANS itself: nothing on provider

Dados.gov.br, "Procedimentos Hospitalares por UF": "These procedures are obtained from the data sent by the health plan operators ... under the Padrão ... TISS" ("Esses procedimentos são obtidos dos dados enviados pelas operadoras ... no âmbito do Padrão ... TISS") (no anonymization note). Banner: "DADOS DE 2025 EM MANUTENÇÃO" due to financial inconsistencies of some health plan operators (VL_ITEM_EVENTO_INFORMADO). https://dados.gov.br/dados/conjuntos-dados/procedimentos-hospitalares-por-uf (page rendered via chromium).

## F. Channel to request inclusion

- **ANS PDA 2026-2028** (page): there is a "Cronograma de Abertura de Bases" with contact `dadosabertos@ans.gov.br` per dataset; "Dados Consolidados do TISS", GPIND/DIDES, semiannual publication, target **31/05/2027**. Same page: forecast of a "public consultation to support the prioritization of data opening" ("consulta pública para subsidiar as priorizações de abertura de dados"). https://www.gov.br/ans/pt-br/acesso-a-informacao/perfil-do-setor/dados-abertos-1/dados-abertos . Class: stated by the ANS. Submitting a request for a new field (type of establishment, legal nature) through this e-mail or in the public consultation is the most fitting path.
- **LAI art. 10**: access request through Fala.BR. I did not open Fala.BR; I indicate it only by the article. Risk: Decreto 7.724 art. 13, III and art. 5º § 2º may support a refusal; justify the research purpose and ask for information aggregated by category (without CNES/CNPJ).

## G. What I did NOT find / did not verify

- No ANS document explaining why the open TISS omits health plan operator and provider, nor the suppression rule (threshold, "single provider").
- Full PDA 2026-2028 (`PDA_2026_2028.pdf`): image-only PDF (37 pp.), no OCR available; **I did not read it**. It may contain a passage on anonymization.
- Plan 2024-2026, Monitoring Report 2024-2026, Lei 6.404, RN 501 on the ANS website, Fala.BR and QUALISS: not opened.
- No RIPD/LGPD opinion on the open TISS.
- Planalto blocks curl (connection reset); legal texts read by headless chromium, in the current version of the site.
