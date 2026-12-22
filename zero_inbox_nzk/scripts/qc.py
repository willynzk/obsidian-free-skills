import json,sys
from pathlib import Path
def load():
    if len(sys.argv)!=2:
        print('USO: python3 scripts/qc.py entrada.json'); return None,2
    try:
        data=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    except Exception as e:
        print(f'REPROVOU: entrada vazia ou JSON invalido ({e.__class__.__name__})'); return None,1
    if not isinstance(data,dict) or not data:
        print('REPROVOU: entrada vazia; nada foi conferido'); return None,1
    return data,0
def finish(problems, ok):
    if problems:
        print(f'REPROVOU: {len(problems)} problema(s)')
        for p in problems: print('-',p)
        return 1
    print('PASSOU:',ok); return 0

from datetime import datetime, timezone
def parse(s):
    try:return datetime.fromisoformat(str(s).replace('Z','+00:00'))
    except Exception:return None
def main():
    d,code=load()
    if d is None:return code
    msgs=d.get('messages'); now=parse(d.get('now')) or datetime.now(timezone.utc); problems=[]
    if not isinstance(msgs,list) or not msgs:return finish(['messages vazio: nenhuma mensagem foi triada'],'')
    seen=set(); counts={}
    for i,m in enumerate(msgs,1):
        if not isinstance(m,dict):problems.append(f'mensagem {i}: formato invalido');continue
        mid=str(m.get('id','')).strip(); sender=str(m.get('sender','')).strip(); subj=str(m.get('subject','')).strip()
        cat=str(m.get('category','')).strip().lower(); pri=str(m.get('priority','')).strip().lower(); nxt=str(m.get('next_step','')).strip()
        if not mid or mid in seen:problems.append(f'mensagem {i}: id ausente ou duplicado ({mid or "vazio"})')
        seen.add(mid)
        if not sender or not subj:problems.append(f'{mid or i}: remetente ou assunto ausente')
        if cat not in {'responder','decidir','aguardar','arquivar'}:problems.append(f'{mid}: categoria invalida: {cat or "vazia"}')
        if pri not in {'alta','media','baixa'}:problems.append(f'{mid}: prioridade invalida: {pri or "vazia"}')
        counts[cat]=counts.get(cat,0)+1
        deadline=parse(m.get('deadline')) if m.get('deadline') else None
        if m.get('deadline') and deadline is None:problems.append(f'{mid}: prazo em formato invalido')
        if deadline and deadline<now and cat!='arquivar':problems.append(f'{mid}: prazo ja venceu e a mensagem continua aberta')
        if deadline and 0 <= (deadline-now).total_seconds() <= 86400 and pri!='alta':problems.append(f'{mid}: vence em ate 24h, mas prioridade nao e alta')
        if cat in {'responder','decidir'} and len(nxt)<12:problems.append(f'{mid}: categoria {cat} sem proximo passo concreto')
        if m.get('question') and cat=='arquivar':problems.append(f'{mid}: tem pergunta esperando resposta, mas foi arquivada')
        if m.get('sensitive') and m.get('auto_reply'):problems.append(f'{mid}: assunto sensivel marcado para resposta automatica')
        if m.get('newsletter') and pri=='alta' and not deadline:problems.append(f'{mid}: newsletter sem prazo marcada como alta prioridade')
    return finish(problems,f"{len(msgs)} mensagens triadas; responder={counts.get('responder',0)}, decidir={counts.get('decidir',0)}, aguardar={counts.get('aguardar',0)}, arquivar={counts.get('arquivar',0)}")
if __name__=='__main__':raise SystemExit(main())
