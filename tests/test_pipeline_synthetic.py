"""Roda os scripts reais sobre o fixture sintético de tests/conftest.py e confere os resultados à mão."""
import csv

import pandas as pd
import pytest

from conftest import run


@pytest.fixture(scope="module")
def analysed(synthetic):
    data, tables, env = synthetic
    run("analysis/01_qualidade_escala.py", env)
    run("analysis/11_B_glosa_eventos.py", env)
    run("analysis/16_D_limiares.py", env)
    return data, tables, env


def test_r2_detecta_item_em_escala(analysed):
    _, tables, _ = analysed
    q2 = pd.read_csv(tables / "q2_classes_escala.csv")
    assert int(q2.loc[q2.evento_escala, "eventos"].sum()) == 1


def test_taxas_principal_e_s1(analysed):
    _, tables, _ = analysed
    q5 = pd.read_csv(tables / "q5_cenarios_taxa_glosa.csv").set_index("cenario")
    assert q5.loc["0 bruto (todos)", "eventos"] == 6
    principal = q5.loc["1 sem evento_escala"]
    assert principal.eventos == 5
    assert principal.taxa_glosa_valor == pytest.approx(2000540 / 2010000)
    assert principal.taxa_glosa_eventos == pytest.approx(3 / 5)
    s1 = q5.loc["4 = 1 e informado < 1 mi (sensibilidade)"]
    assert s1.eventos == 4
    assert s1.taxa_glosa_valor == pytest.approx(540 / 10000)


def test_grupos_pago_com_e_sem_glosa(analysed):
    _, tables, _ = analysed
    b = pd.read_csv(tables / "B_resumo_executivo.csv").set_index(["populacao", "grupo"])
    assert b.loc[("principal", "pago_sem_glosa"), "volume_eventos"] == 1
    assert b.loc[("principal", "pago_com_glosa"), "volume_eventos"] == 2
    assert b.loc[("principal", "pago_com_glosa"), "mediana_informado"] == pytest.approx(3000)


def test_limiar_exclui_evento_grande(analysed):
    _, tables, _ = analysed
    d = pd.read_csv(tables / "D_limiares_informado.csv")
    row = d[(d.corte == "1_mi") & (d.semestre.astype(str) == "ano")].iloc[0]
    assert row.eventos_excluidos == 1
    assert row.taxa_glosa_valor == pytest.approx(540 / 10000)


def test_recalculo_a_parte_coincide(analysed, tmp_path):
    data, tables, env = analysed
    out = tmp_path / "recalc.csv"
    run("review/recalculate.py", dict(env, GLOSA_RECALC_OUT=str(out)))
    r = {(x["numero"], x["item"]): x["valor"] for x in csv.DictReader(open(out))}
    assert int(r[("2", "eventos")]) == 1
    assert float(r[("3", "taxa_valor")]) == pytest.approx(round(2000540 / 2010000, 6))
    assert float(r[("4", "taxa_valor")]) == pytest.approx(0.054)
    assert int(r[("6", "eventos")]) == 2
