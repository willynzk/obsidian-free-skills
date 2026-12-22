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
TARGET={'urgente':15,'alta':60,'normal':240,'baixa':1440}
def parse(s):
    try: return datetime.fromisoformat(str(s).replace('Z','+00:00'))
    except Exception: return None
def main():
    d,code=load()
    if d is None: return code
    rows=d.get('tickets'); now=parse(d.get('now')); p=[]
    if not isinstance(rows,list) or not rows: return finish(['tickets vazio: nenhuma conversa foi conferida'],'')
    if now is None: p.append('now ausente ou invalido: sem relogio nao da para medir espera')
    seen=set(); waits=[]
    for i,t in enumerate(rows,1):
        if not isinstance(t,dict): p.append(f'conversa {i}: formato invalido'); continue
        tid=str(t.get('id','')).strip(); pri=str(t.get('priority','')).strip().lower()
        recv=parse(t.get('received_at')); reply=parse(t.get('first_reply_at')) if t.get('first_reply_at') else None
        if not tid or tid in seen: p.append(f'conversa {i}: id ausente ou duplicado')
        seen.add(tid)
        if pri not in TARGET: p.append(f'{tid}: prioridade invalida: {pri or "vazia"}'); continue
        if recv is None: p.append(f'{tid}: received_at ausente ou invalido'); continue
        if t.get('auto_reply_only') and reply: p.append(f'{tid}: resposta automatica nao conta como primeira resposta de gente')
        end=reply or now
        if end is None: continue
        wait=(end-recv).total_seconds()/60
        if wait<0: p.append(f'{tid}: primeira resposta antes da mensagem chegar'); continue
        waits.append(wait)
        if wait>TARGET[pri]: p.append(f'{tid}: prioridade {pri} esperou {wait:.0f} min, teto e {TARGET[pri]} min'+(' e ainda sem resposta' if not reply else ''))
        if pri=='urgente' and not str(t.get('owner','')).strip(): p.append(f'{tid}: urgente sem responsavel nomeado')
    avg=sum(waits)/len(waits) if waits else 0
    return finish(p,f"{len(rows)} conversas conferidas; espera media {avg:.0f} min; pior espera {max(waits):.0f} min" if waits else '')
if __name__=='__main__': raise SystemExit(main())
