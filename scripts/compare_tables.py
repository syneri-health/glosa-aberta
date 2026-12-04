"""Compara duas pastas de tabelas CSV por valor (não por bytes).

Uso: python scripts/compare_tables.py <pasta_referencia> <pasta_nova> [--rtol 1e-9] [--atol 1e-9]

Para cada CSV: mesmas colunas, mesmo número de linhas e mesmos valores depois de ordenar as linhas.
Números são comparados com tolerância relativa e absoluta (a soma paralela do DuckDB em razões
double varia na ordem de 1e-15 entre execuções); texto é comparado exatamente.
Sai com código 1 se houver qualquer diferença.
"""
import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd


def compare(a, b, rtol, atol):
    if list(a.columns) != list(b.columns):
        return f"colunas diferentes: {list(a.columns)} x {list(b.columns)}"
    if len(a) != len(b):
        return f"linhas: {len(a)} x {len(b)}"
    # ordena pelas colunas de texto e, em seguida, pelos números arredondados
    num = [c for c in a.columns if pd.api.types.is_numeric_dtype(a[c]) and pd.api.types.is_numeric_dtype(b[c])]
    txt = [c for c in a.columns if c not in num]

    def sort(df):
        k = df[txt].astype(str) if txt else pd.DataFrame(index=df.index)
        for c in num:
            k[c] = df[c].round(6)
        return df.loc[k.sort_values(list(k.columns), kind="mergesort").index].reset_index(drop=True)

    a, b = sort(a), sort(b)
    for c in txt:
        x, y = a[c].astype(str), b[c].astype(str)
        if not (x == y).all():
            i = int((x != y).idxmax())
            return f"coluna {c}, linha {i}: {x[i]!r} x {y[i]!r}"
    for c in num:
        x, y = a[c].to_numpy(dtype=float), b[c].to_numpy(dtype=float)
        ok = np.isclose(x, y, rtol=rtol, atol=atol, equal_nan=True)
        if not ok.all():
            i = int(np.argmin(ok))
            return f"coluna {c}, linha {i}: {x[i]!r} x {y[i]!r}"
    return ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ref")
    ap.add_argument("new")
    ap.add_argument("--rtol", type=float, default=1e-9)
    ap.add_argument("--atol", type=float, default=1e-9)
    a = ap.parse_args()
    ref, new = Path(a.ref), Path(a.new)
    names = sorted({p.name for p in ref.glob("*.csv")} | {p.name for p in new.glob("*.csv")})
    bad = 0
    for n in names:
        if not (ref / n).exists() or not (new / n).exists():
            print(f"FALTA   {n} ({'só na nova' if (new / n).exists() else 'só na referência'})")
            bad += 1
            continue
        msg = compare(pd.read_csv(ref / n, keep_default_na=False, na_values=[""]),
                      pd.read_csv(new / n, keep_default_na=False, na_values=[""]), a.rtol, a.atol)
        print(f"{'DIFERE ' if msg else 'IGUAL  '} {n} {msg}")
        bad += bool(msg)
    print(f"\n{len(names) - bad}/{len(names)} tabelas iguais por valor (rtol={a.rtol}, atol={a.atol})")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
