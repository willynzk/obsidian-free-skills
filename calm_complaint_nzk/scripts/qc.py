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
BLAME=['culpa sua','voce errou','nao leu','problema seu','se vira','nao podemos fazer nada']
EMPTY=['lamentamos o ocorrido','pedimos desculpas pelo inconveniente','sua opiniao e importante']
def parse(s):
    try: return datetime.fromisoformat(str(s).replace('Z','+00:00'))
    except Exception: return None
def main():
    d,code=load()
    if d is None: return code
    rows=d.get('complaints'); now=parse(d.get('now')); p=[]
    if not isinstance(rows,list) or not rows: return finish(['complaints vazio: nenhuma reclamacao foi conferida'],'')
    for i,c in enumerate(rows,1):
        if not isinstance(c,dict): p.append(f'reclamacao {i}: formato invalido'); continue
        cid=str(c.get('id','')).strip() or f'reclamacao {i}'
        msg=str(c.get('reply','')).strip(); low=msg.lower()
        fact=str(c.get('fact_confirmed','')).strip(); remedy=str(c.get('remedy','')).strip()
        owner=str(c.get('owner','')).strip(); deadline=parse(c.get('deadline')) if c.get('deadline') else None
        if len(msg)<40: p.append(f'{cid}: resposta curta demais para uma reclamacao')
        for b in BLAME:
            if b in low: p.append(f'{cid}: resposta culpa o cliente ("{b}")')
        if len(fact)<15: p.append(f'{cid}: sem fato confirmado; desculpa sem conferir o que houve nao resolve')
        if len(remedy)<15: p.append(f'{cid}: sem solucao concreta oferecida (troca, reembolso, refazer, credito)')
        if remedy and remedy.lower() not in low: p.append(f'{cid}: solucao declarada nao aparece na resposta enviada ao cliente')
        if not owner: p.append(f'{cid}: sem responsavel nomeado pelo caso')
        if deadline is None: p.append(f'{cid}: sem prazo de resolucao; cliente nao sabe quando volta a resposta')
        elif now and deadline<now: p.append(f'{cid}: prazo de resolucao ja venceu')
        if any(e in low for e in EMPTY) and len(remedy)<15:
            p.append(f'{cid}: desculpa generica sem solucao e so texto bonito')
        if c.get('asks_sensitive'): p.append(f'{cid}: pede dado sensivel no chat (senha, codigo ou cartao completo)')
    return finish(p,f"{len(rows)} reclamacoes com fato, solucao, responsavel e prazo")
if __name__=='__main__': raise SystemExit(main())
