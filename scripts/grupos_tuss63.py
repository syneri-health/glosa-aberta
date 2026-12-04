"""Extrai (código do grupo, descrição) da TUSS 64 versão 202609 (pacote oficial da ANS)
para dictionary/grupos_tuss63.csv. Só rótulo; não entra em cálculo. Uso: python scripts/grupos_tuss63.py <pasta_com_xlsx_extraidos>"""
import sys, glob, os, pandas as pd
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out=[]
for f in sorted(glob.glob(os.path.join(sys.argv[1],'*.xlsx'))):
    for s,d in pd.read_excel(f,sheet_name=None,header=None,dtype=str).items():
        if d.shape[1]<5: continue
        h=d.index[d.iloc[:,3].astype(str).str.contains('Código do grupo',na=False)]
        if len(h)==0: continue
        d=d.iloc[h[0]+1:,[0,3,4]].dropna(); d.columns=['terminologia','codigo_grupo','descricao_grupo']
        out.append(d)
g=pd.concat(out).drop_duplicates().sort_values(['codigo_grupo','terminologia'])
g.to_csv(f'{R}/dictionary/grupos_tuss63.csv',index=False); print(g.to_string())
