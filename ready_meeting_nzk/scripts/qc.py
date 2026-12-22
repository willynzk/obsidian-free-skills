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

from datetime import datetime
GENERIC={'alinhamento','geral','outros','updates','status','conversa'}
def main():
    d,code=load()
    if d is None:return code
    p=[]; title=str(d.get('title','')).strip(); goal=str(d.get('goal','')).strip(); dur=d.get('duration_minutes'); buf=d.get('buffer_minutes',5)
    if len(title)<5:p.append('titulo ausente ou curto demais')
    if len(goal)<20:p.append('objetivo ausente ou vago: escreva a decisao ou entrega esperada')
    try:datetime.fromisoformat(str(d.get('starts_at','')).replace('Z','+00:00'))
    except Exception:p.append('starts_at ausente ou invalido')
    if not isinstance(dur,(int,float)) or dur<10 or dur>480:p.append('duration_minutes deve ficar entre 10 e 480')
    if not isinstance(buf,(int,float)) or buf<0 or buf>60:p.append('buffer_minutes deve ficar entre 0 e 60')
    att=d.get('attendees'); agenda=d.get('agenda'); decisions=d.get('decisions_needed'); reads=d.get('pre_reads',[])
    if not isinstance(att,list) or not att:p.append('attendees vazio: ninguem foi convocado')
    else:
        names=set()
        for a in att:
            if not isinstance(a,dict) or not str(a.get('name','')).strip() or not str(a.get('role','')).strip():p.append('participante sem nome ou papel')
            else:
                n=str(a['name']).strip().lower()
                if n in names:p.append(f'participante duplicado: {a["name"]}')
                names.add(n)
    total=0
    if not isinstance(agenda,list) or not agenda:p.append('agenda vazia: reuniao sem pauta')
    else:
        for item in agenda:
            if not isinstance(item,dict):p.append('item de agenda invalido');continue
            topic=str(item.get('topic','')).strip(); mins=item.get('minutes'); owner=str(item.get('owner','')).strip()
            if len(topic)<8 or topic.lower() in GENERIC:p.append(f'topico vago na agenda: {topic or "vazio"}')
            if not isinstance(mins,(int,float)) or mins<=0:p.append(f'topico sem minutos validos: {topic}')
            else:total+=mins
            if not owner:p.append(f'topico sem dono: {topic}')
    if isinstance(dur,(int,float)) and isinstance(buf,(int,float)) and total>dur-buf:p.append(f'agenda soma {total:g}min e deixa menos que a margem de {buf:g}min numa reuniao de {dur:g}min')
    if not isinstance(decisions,list) or not decisions:p.append('decisions_needed vazio: se nada precisa ser decidido, talvez seja mensagem, nao reuniao')
    else:
        for dec in decisions:
            if not isinstance(dec,dict) or len(str(dec.get('question','')).strip())<12:p.append('decisao sem pergunta clara')
            elif not str(dec.get('owner','')).strip():p.append(f"decisao sem dono: {dec.get('question')}")
            elif not isinstance(dec.get('options'),list) or len(dec['options'])<2:p.append(f"decisao sem pelo menos 2 opcoes: {dec.get('question')}")
    if reads:
        if not isinstance(reads,list):p.append('pre_reads deve ser lista')
        else:
            for r in reads:
                if not isinstance(r,dict) or not str(r.get('title','')).strip() or not str(r.get('source','')).strip():p.append('material previo sem titulo ou fonte')
    return finish(p,f"reuniao de {dur:g}min, agenda {total:g}min, margem {buf:g}min, {len(att or [])} participantes, {len(decisions or [])} decisoes")
if __name__=='__main__':raise SystemExit(main())
