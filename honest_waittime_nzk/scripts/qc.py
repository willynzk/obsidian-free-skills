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
def parse(s):
    try: return datetime.fromisoformat(str(s).replace('Z','+00:00'))
    except Exception: return None
def main():
    d,code=load()
    if d is None: return code
    rows=d.get('queues'); now=parse(d.get('now')); p=[]
    if not isinstance(rows,list) or not rows: return finish(['queues vazio: nenhuma fila foi conferida'],'')
    if now is None: p.append('now ausente ou invalido')
    for i,q in enumerate(rows,1):
        if not isinstance(q,dict): p.append(f'fila {i}: formato invalido'); continue
        name=str(q.get('name','')).strip() or f'fila {i}'
        ahead=q.get('people_ahead'); avg=q.get('avg_minutes_each'); lo=q.get('quoted_min'); hi=q.get('quoted_max')
        upd=parse(q.get('updated_at')) if q.get('updated_at') else None
        nums=[ahead,avg,lo,hi]
        if not all(isinstance(x,(int,float)) for x in nums):
            p.append(f'{name}: faltam numeros da fila (pessoas na frente, media, faixa prometida)'); continue
        if ahead<0 or avg<=0: p.append(f'{name}: pessoas na frente ou media impossivel'); continue
        real=ahead*avg
        if lo<0 or hi<lo: p.append(f'{name}: faixa prometida invalida ({lo}-{hi} min)'); continue
        if hi<real: p.append(f'{name}: prometido ate {hi:.0f} min, mas {ahead:.0f} pessoas x {avg:.0f} min = {real:.0f} min de fila')
        if lo>real*1.5 and real>0: p.append(f'{name}: faixa comeca em {lo:.0f} min para fila de {real:.0f} min; espanta cliente a toa')
        if hi-lo>max(30,real): p.append(f'{name}: faixa larga demais ({lo:.0f}-{hi:.0f} min) nao ajuda o cliente a decidir')
        if upd is None: p.append(f'{name}: sem updated_at; estimativa velha vira mentira')
        elif now and (now-upd).total_seconds()>900: p.append(f'{name}: estimativa de {(now-upd).total_seconds()/60:.0f} min atras, passou de 15 min sem atualizar')
        if real>=30 and not str(q.get('update_promise','')).strip():
            p.append(f'{name}: espera longa sem promessa de aviso se atrasar mais')
    return finish(p,f"{len(rows)} filas com espera prometida batendo com a conta da fila")
if __name__=='__main__': raise SystemExit(main())
