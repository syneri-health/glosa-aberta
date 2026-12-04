# Resultados: de onde vem cada número

Cada número principal do README e do relatório aponta para uma tabela de `results/tables/` e para o script que a gera. Os valores abaixo vêm de `expected/numbers.json`; `make check-numbers` confere cada um contra a tabela, contra o recálculo à parte (`review/recalculate.py`, quando o número existe lá) e contra a forma escrita no README.

*Cobertura do TISS incompleta e variável por operadora; nada aqui é estimativa nacional.*

## Números principais

| Número | Valor exato | Como aparece no texto | Tabela (filtro → coluna) | Script | Recálculo à parte |
|---|---:|---|---|---|---|
| Eventos de internação na base bruta | 8.004.199 | 8.004.199 | `q5_cenarios_taxa_glosa.csv`: `cenario` = `0 bruto (todos)` → `eventos` | `analysis/01_qualidade_escala.py` | `1` / `eventos` |
| Soma do valor informado, bruto (R$) | R$ 593.500.164.637,41 | R$ 593,5 bi | `q5_cenarios_taxa_glosa.csv`: `cenario` = `0 bruto (todos)` → `informado` | `analysis/01_qualidade_escala.py` | `1` / `soma_informado` |
| Soma da glosa, bruto (R$) | R$ 457.556.211.170,37 | R$ 457,6 bi | `q5_cenarios_taxa_glosa.csv`: `cenario` = `0 bruto (todos)` → `glosa` | `analysis/01_qualidade_escala.py` | `1` / `soma_glosa` |
| Taxa de glosa em valor no dado bruto (achado de qualidade do dado, não taxa) | 77,0945% | 77,1% | `q5_cenarios_taxa_glosa.csv`: `cenario` = `0 bruto (todos)` → `taxa_glosa_valor` | `analysis/01_qualidade_escala.py` | não |
| Eventos R2 (item com informado cerca de 1.000 vezes o pago) | 23.902 | 23.902 | `q2_classes_escala.csv`: `evento_escala` = `true` → `eventos` (soma) | `analysis/01_qualidade_escala.py` | `2` / `eventos` |
| Glosa dos eventos R2 (R$) | R$ 438.423.926.278,76 | R$ 438,4 bi | `q2_classes_escala.csv`: `evento_escala` = `true` → `glosa` (soma) | `analysis/01_qualidade_escala.py` | `2` / `soma_glosa` |
| Eventos da população principal (bruto menos R2) | 7.980.297 | 7.980.297 | `q5_cenarios_taxa_glosa.csv`: `cenario` = `1 sem evento_escala` → `eventos` | `analysis/01_qualidade_escala.py` | `3` / `eventos` |
| Taxa de glosa em valor, principal, sem corte | 12,3736% | 12,4% | `q5_cenarios_taxa_glosa.csv`: `cenario` = `1 sem evento_escala` → `taxa_glosa_valor` | `analysis/01_qualidade_escala.py` | `3` / `taxa_valor` |
| Taxa de glosa em número de eventos, principal | 42,1349% | 42,1% | `q5_cenarios_taxa_glosa.csv`: `cenario` = `1 sem evento_escala` → `taxa_glosa_eventos` | `analysis/01_qualidade_escala.py` | `3` / `taxa_numero` |
| Eventos de S1 (principal com informado < R$ 1 mi) | 7.975.313 | 7.975.313 | `q5_cenarios_taxa_glosa.csv`: `cenario` = `4 = 1 e informado < 1 mi (sensibilidade)` → `eventos` | `analysis/01_qualidade_escala.py` | `4` / `eventos` |
| Taxa de glosa em valor, S1 (corte em R$ 1 mi) | 6,9179% | 6,9% | `q5_cenarios_taxa_glosa.csv`: `cenario` = `4 = 1 e informado < 1 mi (sensibilidade)` → `taxa_glosa_valor` | `analysis/01_qualidade_escala.py` | `4` / `taxa_valor` |
| Taxa em valor com corte de informado em R$ 250 mil (limite inferior da faixa) | 6,6469% | 6,6% | `D_limiares_informado.csv`: `corte` = `250_mil`; `semestre` = `ano` → `taxa_glosa_valor` | `analysis/16_D_limiares.py` | `11` / `lim250000_taxa_valor` |
| Taxa em valor com corte de informado em R$ 5 mi (limite superior da faixa) | 7,1860% | 7,2% | `D_limiares_informado.csv`: `corte` = `5_mi`; `semestre` = `ano` → `taxa_glosa_valor` | `analysis/16_D_limiares.py` | `11` / `lim5000000_taxa_valor` |
| Mediana do percentual glosado do informado, eventos com glosa e informado positivo | 4,6786% | 4,7% | `B_pct_glosado_quantis.csv`: `recorte` = `total`; `valor_recorte` = `todos` → `p_p50` | `analysis/11_B_glosa_eventos.py` | não |
| Proporção dos eventos com glosa que perdem menos de 1% do informado | 27,2631% | 27,3% | `B_pct_glosado_faixas.csv`: `populacao` = `principal`; `faixa` = `a_<1%` → `prop_eventos_com_glosa` | `analysis/11_B_glosa_eventos.py` | não |
| Parte do valor glosado nesses eventos | 0,3136% | 0,3% | `B_pct_glosado_faixas.csv`: `populacao` = `principal`; `faixa` = `a_<1%` → `prop_glosa` | `analysis/11_B_glosa_eventos.py` | não |
| Eventos pagos sem glosa, principal | 3.763.396 | 3.763.396 | `B_resumo_executivo.csv`: `populacao` = `principal`; `grupo` = `pago_sem_glosa` → `volume_eventos` | `analysis/11_B_glosa_eventos.py` | `5` / `eventos` |
| Mediana do informado, pagos sem glosa (R$) | R$ 4.396,39 | R$ 4.396 | `B_resumo_executivo.csv`: `populacao` = `principal`; `grupo` = `pago_sem_glosa` → `mediana_informado` | `analysis/11_B_glosa_eventos.py` | `5` / `mediana_informado` |
| Média do informado, pagos sem glosa (R$) | R$ 13.201,88 |  | `B_resumo_executivo.csv`: `populacao` = `principal`; `grupo` = `pago_sem_glosa` → `ticket_medio_informado` | `analysis/11_B_glosa_eventos.py` | `5` / `media_informado` |
| Eventos pagos com glosa, principal | 3.082.585 | 3.082.585 | `B_resumo_executivo.csv`: `populacao` = `principal`; `grupo` = `pago_com_glosa` → `volume_eventos` | `analysis/11_B_glosa_eventos.py` | `6` / `eventos` |
| Mediana do informado, pagos com glosa (R$) | R$ 8.620,04 | R$ 8.620 | `B_resumo_executivo.csv`: `populacao` = `principal`; `grupo` = `pago_com_glosa` → `mediana_informado` | `analysis/11_B_glosa_eventos.py` | `6` / `mediana_informado` |
| Média do informado, pagos com glosa (R$) | R$ 26.452,82 |  | `B_resumo_executivo.csv`: `populacao` = `principal`; `grupo` = `pago_com_glosa` → `ticket_medio_informado` | `analysis/11_B_glosa_eventos.py` | `6` / `media_informado` |
| Eventos do principal com informado de R$ 1 mi ou mais e glosa de 99% ou mais | 564 | 564 | `D_eventos_ge1mi_glosa99.csv`: `dimensao` = `total`; `grupo` = `glosa99` → `n_eventos` | `analysis/16_D_limiares.py` | `12` / `eventos` |
| Parte da glosa do principal nesses 564 eventos | 58,9922% | 59,0% | `D_eventos_ge1mi_glosa99.csv`: `dimensao` = `total`; `grupo` = `glosa99` → `prop_glosa_do_principal` | `analysis/16_D_limiares.py` | `12` / `pct_glosa_principal` |
| Escopo painel, 1º semestre, taxa em valor | 9,3195% | 9,3% | `E_tiss_taxas.csv`: `semestre_periodo_pda` = `2025-01`; `recorte` = `total`; `populacao` = `escopo_painel` → `taxa_glosa_valor` | `analysis/13_E_pda057.py` | `7` / `painel_principal_2025S1_taxa_valor` |
| Escopo painel, 2º semestre, taxa em valor | 22,9823% | 23,0% | `E_tiss_taxas.csv`: `semestre_periodo_pda` = `2025-02`; `recorte` = `total`; `populacao` = `escopo_painel` → `taxa_glosa_valor` | `analysis/13_E_pda057.py` | `7` / `painel_principal_2025S2_taxa_valor` |
| Escopo painel com corte S1, 1º semestre | 8,7816% | 8,8% | `E_tiss_taxas.csv`: `semestre_periodo_pda` = `2025-01`; `recorte` = `total`; `populacao` = `escopo_painel_s1` → `taxa_glosa_valor` | `analysis/13_E_pda057.py` | `7` / `painel_S1_2025S1_taxa_valor` |
| Escopo painel com corte S1, 2º semestre | 7,2423% | 7,2% | `E_tiss_taxas.csv`: `semestre_periodo_pda` = `2025-02`; `recorte` = `total`; `populacao` = `escopo_painel_s1` → `taxa_glosa_valor` | `analysis/13_E_pda057.py` | `7` / `painel_S1_2025S2_taxa_valor` |
| Percentil 99,9 do informado (principal, informado > 0), R$ | R$ 588.603,95 |  | `D_cortes_outliers.csv`: `item` = `p99_9_continuo` → `valor_ou_eventos` | `analysis/12_D_sensibilidade.py` | `8` / `p99_9_informado` |
| Curva ABC, critério 1, eventos com glosa: soma do informado dos itens (R$) | R$ 84.500.634.593,63 | R$ 84,5 bi | `C_01_classes.csv`: `curva` = `c1_com`; `cenario` = `principal`; `classe` = `A` → `total_valor_positivo` | `analysis/20_C_abc.py (rótulos: 21_C_rotulos.py)` | `9` / `crit1_inf_soma_total` |
| Curva ABC, critério 1: chaves na classe A | 125 | 125 | `C_01_classes.csv`: `curva` = `c1_com`; `cenario` = `principal`; `classe` = `A` → `n_chaves` | `analysis/20_C_abc.py (rótulos: 21_C_rotulos.py)` | `9` / `classeA_cum_le_80` |
| Curva ABC, critério 2: soma positiva de informado menos pago (R$) | R$ 18.657.063.057,13 | R$ 18,7 bi | `C_01_classes.csv`: `curva` = `c2_pos`; `cenario` = `principal`; `classe` = `A` → `total_valor_positivo` | `analysis/20_C_abc.py (rótulos: 21_C_rotulos.py)` | `10` / `crit2_dpos_soma_total` |
| Curva ABC, critério 2: chaves na classe A | 4 | 4 | `C_01_classes.csv`: `curva` = `c2_pos`; `cenario` = `principal`; `classe` = `A` → `n_chaves` | `analysis/20_C_abc.py (rótulos: 21_C_rotulos.py)` | `10` / `classeA_cum_le_80` |

## Todas as tabelas

| Tabela | Script |
|---|---|
| `A_anomalias_por_mes.csv` | `analysis/10_A_reconciliacao.py` |
| `A_anomalias_total.csv` | `analysis/10_A_reconciliacao.py` |
| `A_cascata_total.csv` | `analysis/10_A_reconciliacao.py` |
| `A_cascata_uf_mes.csv` | `analysis/10_A_reconciliacao.py` |
| `A_pago0_glosa0_por_mes.csv` | `analysis/10_A_reconciliacao.py` |
| `A_reconciliacao_total.csv` | `analysis/10_A_reconciliacao.py` |
| `A_reconciliacao_uf_mes.csv` | `analysis/10_A_reconciliacao.py` |
| `B_grupos_glosa_pago.csv` | `analysis/11_B_glosa_eventos.py` |
| `B_pct_glosado_faixas.csv` | `analysis/11_B_glosa_eventos.py` |
| `B_pct_glosado_quantis.csv` | `analysis/11_B_glosa_eventos.py` |
| `B_peso_tabela98_s1.csv` | `analysis/16_D_limiares.py` |
| `B_resumo_executivo.csv` | `analysis/11_B_glosa_eventos.py` |
| `B_taxas_glosa.csv` | `analysis/11_B_glosa_eventos.py` |
| `C_00_populacao.csv` | `analysis/20_C_abc.py (rótulos: 21_C_rotulos.py)` |
| `C_01_classes.csv` | `analysis/20_C_abc.py (rótulos: 21_C_rotulos.py)` |
| `C_02_top50.csv` | `analysis/20_C_abc.py (rótulos: 21_C_rotulos.py)` |
| `C_02b_sensibilidade_ge1pct.csv` | `analysis/20_C_abc.py (rótulos: 21_C_rotulos.py)` |
| `C_03_tratamento_peso.csv` | `analysis/20_C_abc.py (rótulos: 21_C_rotulos.py)` |
| `C_04_tratamento_efeito.csv` | `analysis/20_C_abc.py (rótulos: 21_C_rotulos.py)` |
| `C_04b_top10_entram_saem.csv` | `analysis/20_C_abc.py (rótulos: 21_C_rotulos.py)` |
| `C_05a_sobreposicao_A.csv` | `analysis/20_C_abc.py (rótulos: 21_C_rotulos.py)` |
| `C_05b_spearman.csv` | `analysis/20_C_abc.py (rótulos: 21_C_rotulos.py)` |
| `C_05c_cruzamento_classes.csv` | `analysis/20_C_abc.py (rótulos: 21_C_rotulos.py)` |
| `C_05d_A_versus_C.csv` | `analysis/20_C_abc.py (rótulos: 21_C_rotulos.py)` |
| `C_06_por_tabela.csv` | `analysis/20_C_abc.py (rótulos: 21_C_rotulos.py)` |
| `C_07a_S1_resumo.csv` | `analysis/20_C_abc.py (rótulos: 21_C_rotulos.py)` |
| `C_07b_S1_top10.csv` | `analysis/20_C_abc.py (rótulos: 21_C_rotulos.py)` |
| `C_07c_S1_excluidos_por_tabela.csv` | `analysis/20_C_abc.py (rótulos: 21_C_rotulos.py)` |
| `D_cortes_outliers.csv` | `analysis/12_D_sensibilidade.py` |
| `D_eventos_ge1mi_glosa99.csv` | `analysis/16_D_limiares.py` |
| `D_grupos_por_cenario.csv` | `analysis/12_D_sensibilidade.py` |
| `D_limiares_informado.csv` | `analysis/16_D_limiares.py` |
| `D_pago0_glosa0_s1.csv` | `analysis/16_D_limiares.py` |
| `D_taxa_por_uf_principal_s1.csv` | `analysis/16_D_limiares.py` |
| `D_taxas_por_cenario.csv` | `analysis/12_D_sensibilidade.py` |
| `E_comparacao.csv` | `analysis/13_E_pda057.py` |
| `E_contagem_recortes.csv` | `analysis/13_E_pda057.py` |
| `E_diferencas_escopo.csv` | `analysis/13_E_pda057.py` |
| `E_mapeamento_porte_modalidade.csv` | `analysis/13_E_pda057.py` |
| `E_pda057_estatisticas.csv` | `analysis/13_E_pda057.py` |
| `E_salto_2025_02_pda.csv` | `analysis/13_E_pda057.py` |
| `E_tiss_r2_contexto.csv` | `analysis/13_E_pda057.py` |
| `E_tiss_taxas.csv` | `analysis/13_E_pda057.py` |
| `G_cobertura_ligacao.csv` | `analysis/14_G_item5_cnes.py` |
| `G_contagem_classes.csv` | `analysis/14_G_item5_cnes.py` |
| `G_cruzamento_tipo_x_natureza.csv` | `analysis/14_G_item5_cnes.py` |
| `G_perfil_natureza.csv` | `analysis/14_G_item5_cnes.py` |
| `G_perfil_natureza_leitos.csv` | `analysis/14_G_item5_cnes.py` |
| `G_perfil_tipo.csv` | `analysis/14_G_item5_cnes.py` |
| `H_capitulo_cid10.csv` | `analysis/15_H_clinicas.py` |
| `H_carater_atendimento.csv` | `analysis/15_H_clinicas.py` |
| `H_mapa_capitulos_cid10.csv` | `analysis/15_H_clinicas.py` |
| `H_modelo_remuneracao.csv` | `analysis/15_H_clinicas.py` |
| `H_regime_internacao.csv` | `analysis/15_H_clinicas.py` |
| `H_tipo_internacao.csv` | `analysis/15_H_clinicas.py` |
| `q1_razao_item_inf_pago.csv` | `analysis/01_qualidade_escala.py` |
| `q2_classes_escala.csv` | `analysis/01_qualidade_escala.py` |
| `q3_escala_por_mes_porte_modalidade.csv` | `analysis/01_qualidade_escala.py` |
| `q4_escala_por_bloco_id.csv` | `analysis/01_qualidade_escala.py` |
| `q5_cenarios_taxa_glosa.csv` | `analysis/01_qualidade_escala.py` |
| `q6_grandes_sem_sinal.csv` | `analysis/01_qualidade_escala.py` |
| `q7_coerencia_det_cons.csv` | `analysis/01_qualidade_escala.py` |

Figuras: `analysis/30_figuras.py`, só a partir das tabelas acima; legendas em `docs/legendas-figuras.md`.
