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

from datetime import datetime
import re
FAKE={'cliente satisfeito','anonimo','cliente','usuario','comprador'}
def parse(s):
    try: return datetime.fromisoformat(str(s).replace('Z','+00:00'))
    except Exception: return None
def words(s): return set(re.findall(r'[a-z0-9]+',str(s).lower()))
def main():
    d,code=load()
    if d is None: return code
    rows=d.get('testimonials'); now=parse(d.get('now')); p=[]
    if not isinstance(rows,list) or not rows: return finish(['testimonials vazio: nenhum depoimento foi conferido'],'')
    for i,t in enumerate(rows,1):
        if not isinstance(t,dict): p.append(f'depoimento {i}: formato invalido'); continue
        tid=str(t.get('id','')).strip() or f'depoimento {i}'
        quote=str(t.get('quote','')).strip(); author=str(t.get('author','')).strip()
        if len(quote)<20: p.append(f'{tid}: depoimento curto demais para provar alguma coisa')
        if not author or author.lower() in FAKE: p.append(f'{tid}: autor generico ("{author or "vazio"}"); depoimento sem gente de verdade nao prova nada')
        if not t.get('permission'): p.append(f'{tid}: sem permissao declarada da pessoa para publicar')
        when=parse(t.get('date'))
        if when is None: p.append(f'{tid}: sem data do depoimento')
        elif now and when>now: p.append(f'{tid}: data do depoimento esta no futuro')
        if not str(t.get('product','')).strip(): p.append(f'{tid}: sem dizer de qual produto ou servico e o depoimento')
        rating=t.get('rating')
        if rating is not None and not (isinstance(rating,(int,float)) and 1<=rating<=5):
            p.append(f'{tid}: nota fora da faixa de 1 a 5')
        if t.get('incentive') and not t.get('incentive_disclosed'):
            p.append(f'{tid}: pessoa ganhou algo pelo depoimento e isso nao esta avisado no post')
        if t.get('edited'):
            orig=str(t.get('original_quote','')).strip()
            if not orig: p.append(f'{tid}: depoimento editado sem guardar o texto original')
            else:
                a,b=words(quote),words(orig)
                overlap=len(a&b)/max(1,len(a|b))
                if overlap<0.5: p.append(f'{tid}: edicao mudou o sentido (so {overlap:.0%} das palavras batem com o original)')
    return finish(p,f"{len(rows)} depoimentos com autor, permissao, data e edicao honesta")
if __name__=='__main__': raise SystemExit(main())
