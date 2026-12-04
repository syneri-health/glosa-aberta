"""Acrescenta a coluna `rotulo` (nome do termo TUSS, versão 202609) aos CSVs C_* que têm colunas tabela+codigo.
Só nome: não entra em cálculo. Tabelas rotuladas: 18 (diárias/taxas), 19 (materiais/OPME), 20 (medicamentos),
22 (procedimentos) e 63 (grupos; aba 'Tab 63' de 'TUSS - Demais terminologias'). Tabelas 90/98 (pacotes de
operadora) e 00 (tabela própria; código literal 'TABELA PROPRIA') ficam sem rótulo: não há dicionário. Para a TUSS 19 e 20, o rótulo é "Termo | Apresentação". Idempotente.
Executar depois de 20_C_abc.py: python analysis/21_C_rotulos.py
"""
import os, glob, openpyxl
import pandas as pd
from _paths import TABLES, DICT, EXTERNAL
D = f"{EXTERNAL}/tuss_202609/"
if not os.path.isdir(D):
    print(f"TUSS 202609 ausente em {D} (opcional; só rótulo). Rótulos não acrescentados: as tabelas C_* ficam sem a coluna rotulo.")
    raise SystemExit(0)
F = {'22': [D + "TUSS 22 - PROCEDIMENTOS E EVENTOS EM SAÚDE - VERSÃO 202609.xlsx"],
     '20': [D + "TUSS 20 - Medicamentos - VERSÃO 202609.xlsx"],
     '18': [D + "TUSS 18 - DIÁRIAS E TAXAS - VERSÃO 202609.xlsx"],
     '63': [D + "TUSS - Demais terminologias - VERSÃO 202609.xlsx"],
     '19': [p for p in sorted(glob.glob(D + "TUSS 19 - materiais e OPME - VERSÃO 202609/*PARTE_*.xlsx")) if not os.path.basename(p).startswith("~$")]}
norm = lambda x: str(x).strip().lstrip('0') if x is not None else ''
files = [f for f in sorted(glob.glob(f'{TABLES}/C_*.csv'))]
dfs = {}
for f in files:
    df = pd.read_csv(f, dtype={'tabela': str, 'codigo': str})
    if {'tabela', 'codigo'} <= set(df.columns): dfs[f] = df
need = {t: set() for t in F}
for df in dfs.values():
    for t, cod in zip(df['tabela'], df['codigo']):
        if t in need: need[t].add(norm(cod))
lab = {}
for t, fl in F.items():
    for fn in fl:
        wb = openpyxl.load_workbook(fn, read_only=True, data_only=True)
        ws = wb['Tab 63'] if t == '63' else wb.worksheets[-1]
        for r in ws.iter_rows(values_only=True):
            if r and r[0] is not None and norm(r[0]) in need[t]:
                nome = str(r[1]).strip() if r[1] else ''
                if t in ('19', '20') and len(r) > 2 and r[2]: nome += ' | ' + str(r[2]).strip()
                lab.setdefault((t, norm(r[0])), nome)
        wb.close()
# tabela 63: fonte primária = dictionary/grupos_tuss63.csv (TUSS 64 v202609, gerado por scripts/04_grupos_tuss63.py);
# códigos ausentes dele usam a aba 'Tab 63' lida acima. Divergências de texto são impressas.
g63 = pd.read_csv(f'{DICT}/grupos_tuss63.csv', dtype=str)
for cod, d in zip(g63['codigo_grupo'], g63['descricao_grupo']):
    k = ('63', norm(cod))
    if k in lab and lab[k].strip().upper() != d.strip().upper(): print('DIVERGE tab63', cod, lab[k], '|', d)
    lab[k] = d.strip()
for f, df in dfs.items():
    if 'rotulo' in df.columns: df = df.drop(columns=['rotulo'])
    df.insert(list(df.columns).index('codigo') + 1, 'rotulo',
              [lab.get((t, norm(c)), '') for t, c in zip(df['tabela'], df['codigo'])])
    df.to_csv(f, index=False)
    print(f, 'sem rótulo (tab 18/19/20/22):', int(((df['rotulo'] == '') & df['tabela'].isin(F)).sum()), 'de', int(df['tabela'].isin(F).sum()))
