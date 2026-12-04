"""Testes das ferramentas de conferência (sem dados reais)."""
import hashlib
import importlib.util
import json
from pathlib import Path

import pandas as pd

REPO = Path(__file__).resolve().parent.parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, REPO / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_formato_brasileiro():
    cn = load("check_numbers")
    assert cn.render(0.7709453820453563, "pct1") == "77,1%"
    assert cn.render(457556211170.37, "bi1") == "457,6"
    assert cn.render(8004199, "int") == "8.004.199"
    assert cn.render(8620.04, "int") == "8.620"


def test_textos_do_expected_batem_com_valores():
    cn = load("check_numbers")
    numbers = json.load(open(REPO / "expected" / "numbers.json", encoding="utf-8"))["numeros"]
    assert len(numbers) >= 30
    for n in numbers:
        if "texto" in n:
            assert cn.render(float(n["valor"]), n["formato"]) == n["texto"], n["id"]


def test_valor_da_tabela_com_filtro_e_soma(tmp_path, monkeypatch):
    cn = load("check_numbers")
    pd.DataFrame({"g": ["a", "b", "b"], "v": [1.0, 2.0, 3.0]}).to_csv(tmp_path / "t.csv", index=False)
    monkeypatch.setattr(cn, "TABLES", tmp_path)
    assert cn.table_value({"tabela": "t.csv", "coluna": "v", "filtro": {"g": "a"}}) == 1.0
    assert cn.table_value({"tabela": "t.csv", "coluna": "v", "filtro": {"g": "b"}, "agregacao": "sum"}) == 5.0


def test_compare_tables_ignora_ordem_e_ruido(tmp_path):
    ct = load("compare_tables")
    a = pd.DataFrame({"k": ["x", "y"], "v": [0.1, 0.2]})
    b = pd.DataFrame({"k": ["y", "x"], "v": [0.2 + 3e-15, 0.1]})
    assert ct.compare(a, b, 1e-9, 1e-9) == ""
    c = pd.DataFrame({"k": ["x", "y"], "v": [0.1, 0.25]})
    assert ct.compare(a, c, 1e-9, 1e-9) != ""


def test_sha256_e_conferencia(tmp_path, monkeypatch):
    dl = load("download")
    f = tmp_path / "parquet" / "x.bin"
    f.parent.mkdir()
    f.write_bytes(b"glosa-aberta")
    monkeypatch.setattr(dl, "DATA", tmp_path)
    digest = hashlib.sha256(b"glosa-aberta").hexdigest()
    row = {"caminho_local": "parquet/x.bin", "sha256": digest, "url": ""}
    assert dl.process(row, verify_only=True)[1] == "OK"
    assert dl.process(dict(row, sha256="0" * 64), verify_only=True)[1] == "SHA_DIFERENTE"


def test_manifesto_sem_caminho_local():
    text = (REPO / "manifest" / "MANIFESTO.csv").read_text(encoding="utf-8")
    assert "/home/" not in text and "C:\\" not in text
    rows = [r for r in text.splitlines()[1:] if r.startswith("ans_tiss_hospitalar")]
    assert len(rows) == 972
