"""Confere os números principais contra expected/numbers.json.

Três conferências por número:
  1. tabela: o valor na tabela de $GLOSA_TABLES_DIR (padrão results/tables), gerada por analysis/;
  2. recálculo: o mesmo número calculado à parte por review/recalculate.py direto dos parquets
     (só com --recalculate; roda o script e lê a saída);
  3. texto: a forma usada no README (por exemplo "12,4%") corresponde ao valor esperado.

Uso:
  python scripts/check_numbers.py                 # tabelas + texto
  python scripts/check_numbers.py --recalculate   # também recalcula dos parquets ($GLOSA_DATA_DIR)
Sai com código 1 se algum número não bater.
"""
import argparse
import csv
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import pandas as pd

REPO = Path(__file__).resolve().parent.parent
TABLES = Path(os.environ.get("GLOSA_TABLES_DIR", REPO / "results" / "tables")).resolve()
EXPECTED = REPO / "expected" / "numbers.json"


def br(x, decimals):
    s = f"{x:,.{decimals}f}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".")


def render(value, fmt):
    if fmt == "pct1":
        return br(value * 100, 1) + "%"
    if fmt == "bi1":
        return br(value / 1e9, 1)
    if fmt == "int":
        return br(value, 0)
    raise ValueError(fmt)


def table_value(spec):
    df = pd.read_csv(TABLES / spec["tabela"], dtype=str, keep_default_na=False)
    for k, v in spec["filtro"].items():
        df = df[df[k] == v]
    vals = df[spec["coluna"]].astype(float)
    if spec.get("agregacao") == "sum":
        return float(vals.sum())
    if len(df) != 1:
        raise ValueError(f"{len(df)} linhas para o filtro {spec['filtro']} em {spec['tabela']}")
    return float(vals.iloc[0])


def run_recalc():
    out = Path(tempfile.mkdtemp()) / "recalc.csv"
    env = dict(os.environ, GLOSA_RECALC_OUT=str(out))
    subprocess.run([sys.executable, str(REPO / "review" / "recalculate.py")], check=True, env=env,
                   stdout=subprocess.DEVNULL)
    return {(r["numero"], r["item"]): r["valor"] for r in csv.DictReader(open(out))}


def check(numbers, recalc=None):
    failures = []
    for n in numbers:
        exp = float(n["valor"])
        try:
            got = table_value(n["fonte"])
            ok = abs(got - exp) <= n["tolerancia_abs"] + 1e-12
        except Exception as e:  # noqa: BLE001
            got, ok = repr(e), False
        line = [f"{n['id']:<34}", "tabela " + ("OK " if ok else "FALHA"), f"esperado={exp!r} obtido={got!r}" if not ok else ""]
        if not ok:
            failures.append((n["id"], "tabela", exp, got))
        if "texto" in n:
            t = render(exp, n["formato"])
            tok = t == n["texto"].lstrip("R$ ")
            line.insert(2, "texto " + ("OK " if tok else f"FALHA ({t} x {n['texto']})"))
            if not tok:
                failures.append((n["id"], "texto", n["texto"], t))
        if recalc is not None and "recalculo" in n:
            r = n["recalculo"]
            raw = recalc.get((r["numero"], r["item"]))
            rok = raw is not None and abs(float(raw) - exp) <= r["tolerancia_abs"] + 1e-12
            line.insert(2, "recálculo " + ("OK " if rok else f"FALHA ({raw})"))
            if not rok:
                failures.append((n["id"], "recálculo", exp, raw))
        print("  ".join(x for x in line if x))
    return failures


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--recalculate", action="store_true", help="roda review/recalculate.py e compara também")
    a = ap.parse_args()
    numbers = json.load(open(EXPECTED, encoding="utf-8"))["numeros"]
    recalc = run_recalc() if a.recalculate else None
    failures = check(numbers, recalc)
    print(f"\n{len(numbers)} números; {len(failures)} falha(s). Tabelas lidas de {TABLES}")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
