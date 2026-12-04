"""Lista os arquivos remotos esperados (HOSPITALAR 2025 todas UFs, dicionário, PDA 057) com data e tamanho do índice Apache."""
import re, urllib.request, csv, sys, html
B='https://dadosabertos.ans.gov.br/FTP/PDA/'
def ls(url):
    t=urllib.request.urlopen(url,timeout=120).read().decode('utf-8','replace')
    out=[]
    for m in re.finditer(r'<a href="([^"?/][^"]*)">[^<]*</a>\s*</td><td[^>]*>\s*([0-9-]+ [0-9:]+)\s*</td><td[^>]*>\s*([^<]*)</td>',t):
        out.append((html.unescape(urllib.parse.unquote(m.group(1))),m.group(2),m.group(3).strip()))
    if not out:  # formato pre
        for m in re.finditer(r'href="([^"?/][^"]*)".*?(\d{4}-\d\d-\d\d \d\d:\d\d)\s+(\S+)',t):
            out.append((urllib.parse.unquote(m.group(1)),m.group(2),m.group(3)))
    return out
import urllib.parse
rows=[]
for d in ['TISS/DICIONARIO/','painel_de_glosas-057/','painel_de_glosas-057/dados/']:
    try:
        for n,dt,sz in ls(B+d): rows.append((B+d+n,dt,sz))
    except Exception as e: print('ERRO',d,e,file=sys.stderr)
ufs=[n.strip('/') for n,_,_ in ls(B+'TISS/HOSPITALAR/2025/')] if False else None
t=urllib.request.urlopen(B+'TISS/HOSPITALAR/2025/',timeout=120).read().decode()
ufs=sorted(set(re.findall(r'href="([A-Z]{2})/"',t)))
for uf in ufs:
    for n,dt,sz in ls(B+f'TISS/HOSPITALAR/2025/{uf}/'): rows.append((B+f'TISS/HOSPITALAR/2025/{uf}/'+n,dt,sz))
w=csv.writer(open(sys.argv[1],'w',newline='')); w.writerow(['url','last_modified','size_idx']); w.writerows(rows)
print(len(ufs),'UFs',len(rows),'linhas')
