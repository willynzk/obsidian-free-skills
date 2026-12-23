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

from datetime import date
def parse(s):
    try: return date.fromisoformat(str(s)[:10])
    except Exception: return None
def main():
    d,code=load()
    if d is None: return code
    rows=d.get('subscriptions'); p=[]; today=parse(d.get('today'))
    if today is None: p.append('today ausente: sem a data de hoje nao da para saber o que vence')
    if not isinstance(rows,list) or not rows: return finish(p+['subscriptions vazio: nenhuma assinatura foi conferida'],'')
    total=0.0
    for i,s in enumerate(rows,1):
        if not isinstance(s,dict): p.append(f'assinatura {i}: formato invalido'); continue
        name=str(s.get('name','')).strip() or f'assinatura {i}'
        try: amount=float(s.get('amount')); cycle=float(s.get('cycle_months',1))
        except Exception: p.append(f'{name}: valor ou ciclo ausente'); continue
        if amount<=0 or cycle<=0: p.append(f'{name}: valor/ciclo precisa ser maior que zero'); continue
        monthly=amount/cycle; total+=monthly
        decision=str(s.get('decision','')).strip().lower()
        if decision not in ('keep','cancel','review'): p.append(f'{name}: sem decisao (keep/cancel/review); assinatura sem decisao renova sozinha')
        try: unused=int(s.get('last_used_days'))
        except Exception: unused=None; p.append(f'{name}: sem dizer ha quantos dias nao usa')
        if unused is not None and unused>=60 and decision=='keep' and not str(s.get('keep_reason','')).strip():
            p.append(f'{name}: {unused} dias sem usar e decisao de manter sem motivo escrito; e o vazamento classico')
        if not str(s.get('cancel_path','')).strip(): p.append(f'{name}: sem caminho de cancelamento anotado; descobrir na pressa e como nao cancelar')
        trial=parse(s.get('trial_ends_at'))
        if trial and today and 0<=(trial-today).days<=3 and decision not in ('cancel','keep'):
            p.append(f'{name}: teste gratis acaba em {(trial-today).days} dia(s) e ninguem decidiu; vai virar cobranca')
        if s.get('price_increased') and decision=='keep' and not s.get('price_increase_accepted'):
            p.append(f'{name}: preco subiu e a renovacao foi mantida sem aceitar o novo valor de proposito')
    declared=d.get('declared_monthly_total')
    if declared is None: p.append('declared_monthly_total ausente: sem o total declarado nao da para pegar conta errada')
    elif abs(float(declared)-total)>0.05:
        p.append(f'total mensal declarado R$ {float(declared):.2f} nao bate com a soma real R$ {total:.2f} (plano anual entra dividido por 12)')
    return finish(p,f"{len(rows)} assinaturas conferidas, total mensal real R$ {total:.2f}, toda renovacao com decisao")
if __name__=='__main__': raise SystemExit(main())
