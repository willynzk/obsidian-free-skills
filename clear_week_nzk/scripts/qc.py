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

from datetime import date
VAGUE={'continuar','seguir','ver','avaliar','trabalhar','avancar'}
def parse(s):
    try:return date.fromisoformat(str(s))
    except Exception:return None
def main():
    d,code=load()
    if d is None:return code
    p=[]; today=parse(d.get('today')) or date.today(); ups=d.get('updates')
    if not parse(d.get('week_start')):p.append('week_start ausente ou invalido')
    if not isinstance(ups,list) or not ups:return finish(p+['updates vazio: semana sem nenhuma frente conferida'],'')
    seen=set(); greens=yellows=reds=0
    for u in ups:
        if not isinstance(u,dict):p.append('atualizacao invalida');continue
        proj=str(u.get('project','')).strip(); status=str(u.get('status','')).strip().lower(); done=u.get('done'); nxt=str(u.get('next_step','')).strip(); owner=str(u.get('owner','')).strip(); due=parse(u.get('due'))
        if not proj or proj.lower() in seen:p.append(f'projeto ausente ou duplicado: {proj or "vazio"}')
        seen.add(proj.lower())
        if status not in {'verde','amarelo','vermelho'}:p.append(f'{proj}: status invalido: {status or "vazio"}')
        greens+=status=='verde';yellows+=status=='amarelo';reds+=status=='vermelho'
        if not isinstance(done,list) or not [x for x in done if str(x).strip()]:p.append(f'{proj}: nada entregue declarado')
        if not str(u.get('evidence','')).strip():p.append(f'{proj}: entrega sem prova ou fonte')
        if len(nxt)<14 or nxt.lower().split(' ')[0] in VAGUE:p.append(f'{proj}: proximo passo vago: {nxt or "vazio"}')
        if not owner:p.append(f'{proj}: sem dono')
        if not due:p.append(f'{proj}: prazo ausente ou invalido')
        elif due<today:p.append(f'{proj}: prazo venceu em {due.isoformat()}')
        blocker=str(u.get('blocker','')).strip()
        if blocker and status=='verde':p.append(f'{proj}: status verde com bloqueio declarado')
        if blocker and not str(u.get('unblock_action','')).strip():p.append(f'{proj}: bloqueio sem acao para destravar')
        metric=u.get('metric')
        if metric:
            try:
                prev=float(metric['previous']); cur=float(metric['current']); declared=float(metric['change_percent'])
                real=((cur-prev)/prev*100) if prev else 0
                if abs(real-declared)>0.6:p.append(f'{proj}: variacao declarada {declared:g}% nao bate com {prev:g} -> {cur:g} ({real:.1f}%)')
            except Exception:p.append(f'{proj}: metrica incompleta ou numerica invalida')
    return finish(p,f"{len(ups)} frentes conferidas; verde={greens}, amarelo={yellows}, vermelho={reds}")
if __name__=='__main__':raise SystemExit(main())
