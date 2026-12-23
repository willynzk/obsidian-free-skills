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
TERMS=['publicidade','publi','parceria paga','patrocinado','#ad','recebido da marca','link afiliado','comissao de afiliado']
def main():
    d,code=load()
    if d is None: return code
    rows=d.get('posts'); p=[]
    if not isinstance(rows,list) or not rows: return finish(['posts vazio: nenhum post foi conferido'],'')
    for i,r in enumerate(rows,1):
        if not isinstance(r,dict): p.append(f'post {i}: formato invalido'); continue
        pid=str(r.get('id','')).strip() or f'post {i}'
        caption=str(r.get('caption','')).strip(); low=caption.lower()
        commercial=bool(r.get('paid') or r.get('gifted') or r.get('affiliate'))
        if not caption: p.append(f'{pid}: legenda vazia'); continue
        if commercial:
            found=[low.find(t) for t in TERMS if t in low]
            if not found:
                p.append(f'{pid}: post comercial sem aviso de publicidade na legenda')
            elif min(found)>80:
                p.append(f'{pid}: aviso de publicidade so aparece no caractere {min(found)}; tem que estar no comeco, antes do "ver mais"')
            tags=low.count('#')
            if found and min(found)>0 and tags>=10 and low.find('#')<min(found):
                p.append(f'{pid}: aviso escondido depois de {tags} hashtags')
            if r.get('paid') and not r.get('platform_label'):
                p.append(f'{pid}: post pago sem o selo de parceria da plataforma ligado')
            if r.get('affiliate') and 'afiliado' not in low:
                p.append(f'{pid}: link afiliado sem avisar que rende comissao')
        if r.get('ai_generated') and not r.get('ai_label'):
            p.append(f'{pid}: conteudo feito com IA sem rotulo de IA')
    return finish(p,f"{len(rows)} posts com aviso comercial no comeco e rotulo de IA quando precisa")
if __name__=='__main__': raise SystemExit(main())
