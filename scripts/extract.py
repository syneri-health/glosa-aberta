"""Extrai cada zip HOSPITALAR de $GLOSA_DATA_DIR/ans para $GLOSA_DATA_DIR/extracted (nome de arquivo saneado, sem caminhos),
detecta codificação e registra cabeçalho, nº de membros e BOM por arquivo em $GLOSA_DATA_DIR/extracted/cabecalhos.csv."""
import zipfile, glob, csv, codecs
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'analysis'))
from _paths import ANS, EXTRACTED  # noqa: E402
out=[]
for z in sorted(glob.glob(f'{ANS}/TISS/HOSPITALAR/2025/*/*.zip')):
    dest=os.path.join(EXTRACTED,'TISS','HOSPITALAR','2025',os.path.basename(os.path.dirname(z))); os.makedirs(dest,exist_ok=True)
    with zipfile.ZipFile(z) as zf:
        names=[i for i in zf.infolist() if not i.is_dir()]
        for i in names:
            base=os.path.basename(i.filename)
            assert base and '..' not in base, i.filename
            p=os.path.join(dest,base)
            if not (os.path.exists(p) and os.path.getsize(p)==i.file_size):
                with zf.open(i) as src, open(p,'wb') as dst:
                    while True:
                        b=src.read(1<<22)
                        if not b: break
                        dst.write(b)
            with open(p,'rb') as f: head=f.read(200000)
            bom=head.startswith(codecs.BOM_UTF8)
            try: head.decode('utf-8'); enc='utf-8'
            except UnicodeDecodeError: enc='nao-utf8'
            first=head.split(b'\n',1)[0]
            crlf=first.endswith(b'\r')
            hdr=first.rstrip(b'\r').decode('utf-8-sig','replace')
            out.append(dict(zip=os.path.relpath(z,ANS),membro=base,n_membros=len(names),tamanho=i.file_size,bom=bom,enc_amostra=enc,crlf=crlf,cabecalho=hdr))
with open(f'{EXTRACTED}/cabecalhos.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print(len(out),'membros')
