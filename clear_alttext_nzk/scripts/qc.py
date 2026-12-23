import json,sys
from pathlib import Path
def load():
    if len(sys.argv)!=2:
        print('USO: python3 scripts/qc.py entrada.json'); return None,2
    try: data=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    except Exception as e:
        print(f'REPROVOU: entrada vazia ou JSON invalido ({e.__class__.__name__})'); return None,1
    if not isinstance(data,dict) or not data:
        print('REPROVOU: entrada vazia; nada foi conferido'); return None,1
    return data,0
def finish(problems,ok):
    if problems:
        print(f'REPROVOU: {len(problems)} problema(s)')
        for p in problems: print('-',p)
        return 1
    print('PASSOU:',ok); return 0

import re
ROLES={'informativa','decorativa','funcional','grafico','texto'}
def main():
    d,code=load()
    if d is None: return code
    rows=d.get('images'); p=[]
    if not isinstance(rows,list) or not rows: return finish(['images vazio: nenhuma imagem foi conferida'],'')
    for i,r in enumerate(rows,1):
        if not isinstance(r,dict): p.append(f'imagem {i}: formato invalido'); continue
        iid=str(r.get('id','')).strip() or f'imagem {i}'
        role=str(r.get('role','')).strip().lower(); alt=str(r.get('alt','') or '').strip()
        caption=str(r.get('caption','') or '').strip()
        if role not in ROLES: p.append(f'{iid}: papel invalido: {role or "vazio"}'); continue
        if role=='decorativa':
            if alt: p.append(f'{iid}: imagem decorativa com texto alternativo vira ruido para quem usa leitor de tela')
            continue
        if not alt: p.append(f'{iid}: sem texto alternativo; quem nao ve a imagem perde a informacao'); continue
        if len(alt)>125: p.append(f'{iid}: texto alternativo com {len(alt)} caracteres, teto de 125; detalhe longo vai na descricao longa')
        low=alt.lower()
        if re.search(r'\.(jpg|jpeg|png|webp|gif)\b',low) or re.match(r'^(img|dsc|foto|imagem)[ _-]?\d+$',low):
            p.append(f'{iid}: texto alternativo e nome de arquivo, nao descricao')
        if low.startswith(('imagem de','foto de','image of','picture of')):
            p.append(f'{iid}: comeca com "imagem de/foto de"; o leitor de tela ja anuncia que e imagem')
        if caption and low==caption.lower():
            p.append(f'{iid}: texto alternativo repete a legenda palavra por palavra; quem ouve recebe o mesmo texto duas vezes')
        words=re.findall(r'[a-z0-9]+',low)
        for w in set(words):
            if len(w)>3 and words.count(w)>=4:
                p.append(f'{iid}: palavra "{w}" repetida {words.count(w)} vezes; parece encher de palavra-chave, nao descrever')
        if role=='funcional' and not str(r.get('destination','')).strip():
            p.append(f'{iid}: imagem clicavel sem destino declarado; o texto tem que dizer para onde o clique leva')
        if role=='grafico':
            longd=str(r.get('long_description','') or '').strip()
            if len(longd)<40 or not any(c.isdigit() for c in longd):
                p.append(f'{iid}: grafico sem descricao longa com os numeros principais')
        if role=='texto':
            visible=str(r.get('visible_text','') or '').strip()
            if not visible or visible.lower() not in low:
                p.append(f'{iid}: imagem com texto, mas o texto visivel nao esta transcrito no alternativo')
    return finish(p,f"{len(rows)} imagens com texto alternativo util, curto e sem repetir a legenda")
if __name__=='__main__': raise SystemExit(main())
