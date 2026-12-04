"""Baixa os dados do estudo e confere o SHA-256 de cada arquivo.

Três fontes:

  --source ans       arquivos originais da ANS listados em manifest/MANIFESTO.csv (972 zips do TISS
                     hospitalar 2025, dicionário e PDA 057). A ANS republica e sobrescreve arquivos:
                     se o SHA-256 não bater, a edição mudou e os números podem mudar.
  --source release   snapshot dos parquets convertidos, publicado como assets do GitHub Release v1.0.0
                     e conferido contra data/SHA256SUMS. É o caminho para reprodução exata.
  --source zenodo    o mesmo snapshot, arquivado no Zenodo (DOI 10.5281/zenodo.24808940), conferido
                     contra o mesmo data/SHA256SUMS. Fonte alternativa ao GitHub.

  --verify-only      não baixa nada; só confere o SHA-256 dos arquivos já presentes.

Destino: $GLOSA_DATA_DIR (padrão ./data). Exemplos:

  python scripts/download.py --source release
  python scripts/download.py --source zenodo
  python scripts/download.py --source ans
  python scripts/download.py --source ans --verify-only
"""
import argparse
import concurrent.futures as cf
import csv
import hashlib
import os
import sys
import time
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DATA = Path(os.environ.get("GLOSA_DATA_DIR", REPO / "data")).resolve()
MANIFEST = REPO / "manifest" / "MANIFESTO.csv"
SUMS = REPO / "data" / "SHA256SUMS"
# Endereço dos assets do Release. Ajustável por variável de ambiente.
RELEASE_URL = os.environ.get(
    "GLOSA_RELEASE_URL", "https://github.com/syneri-health/glosa-aberta/releases/download/v1.0.0"
)
# Registro do snapshot no Zenodo (DOI 10.5281/zenodo.24808940). Ajustável por variável de ambiente.
ZENODO_DOI = "10.5281/zenodo.24808940"
ZENODO_URL = os.environ.get(
    "GLOSA_ZENODO_URL", "https://zenodo.org/records/" + ZENODO_DOI.rsplit(".", 1)[1] + "/files"
)
ANS_TYPES = {"ans_tiss_hospitalar", "ans_tiss_dicionario", "ans_pda057", "govbr_ficha_pda057"}
USER_AGENT = "glosa-aberta/1.0 (+https://github.com/syneri-health/glosa-aberta)"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def fetch(url, dest, tries=3):
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_name(dest.name + ".part")
    err = ""
    for t in range(1, tries + 1):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=600) as resp, open(tmp, "wb") as f:
                while True:
                    b = resp.read(1 << 20)
                    if not b:
                        break
                    f.write(b)
            os.replace(tmp, dest)
            return ""
        except Exception as e:  # noqa: BLE001
            err = repr(e)
            time.sleep(5 * t)
    return err


def ans_rows():
    rows = list(csv.DictReader(open(MANIFEST, encoding="utf-8")))
    return [r for r in rows if r["tipo"] in ANS_TYPES]


def release_rows(base=None):
    base = base or RELEASE_URL
    if not SUMS.exists():
        sys.exit(f"{SUMS} não encontrado")
    out = []
    for line in SUMS.read_text().splitlines():
        if line.strip():
            digest, name = line.split(maxsplit=1)
            name = name.lstrip("*")
            out.append(dict(nome=name, url=f"{base}/{name}" + ("?download=1" if "zenodo.org" in base else ""), caminho_local=f"parquet/{name}", sha256=digest))
    return out


def process(row, verify_only):
    dest = DATA / row["caminho_local"]
    if not verify_only and not (dest.exists() and sha256(dest) == row["sha256"]):
        err = fetch(row["url"], dest)
        if err:
            return row["caminho_local"], "FALHA_DOWNLOAD", err
    if not dest.exists():
        return row["caminho_local"], "AUSENTE", ""
    got = sha256(dest)
    return row["caminho_local"], "OK" if got == row["sha256"] else "SHA_DIFERENTE", got


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source", choices=["ans", "release", "zenodo"], required=True)
    ap.add_argument("--verify-only", action="store_true")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--only", help="só um tipo do manifesto (ex.: ans_pda057, ans_tiss_hospitalar)")
    a = ap.parse_args()
    if a.source == "ans":
        rows = ans_rows()
    elif a.source == "zenodo":
        rows = release_rows(ZENODO_URL)
    else:
        rows = release_rows()
    if a.only:
        rows = [r for r in rows if r.get("tipo") == a.only]
    print(f"{len(rows)} arquivos; destino {DATA}; {'só conferência' if a.verify_only else 'download'}")
    with cf.ThreadPoolExecutor(a.workers) as ex:
        res = list(ex.map(lambda r: process(r, a.verify_only), rows))
    bad = [r for r in res if r[1] != "OK"]
    print(f"OK: {len(res) - len(bad)}/{len(res)}")
    for path, status, info in bad[:50]:
        print(f"  {status}: {path} {info}")
    if bad and a.source == "ans":
        print("SHA-256 diferente indica que a ANS republicou o arquivo. Para reprodução exata, use --source release.")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
