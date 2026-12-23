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

import math
def main():
    d,code=load()
    if d is None: return code
    p=[]
    try: essential=float(d.get('monthly_essential')); target=float(d.get('months_target'))
    except Exception: return finish(['monthly_essential/months_target ausentes: sem gasto essencial e meta em meses nao ha reserva'],'')
    try: saved=float(d.get('current_saved',0)); contrib=float(d.get('monthly_contribution',0))
    except Exception: saved=contrib=0
    if essential<=0: p.append('gasto essencial mensal precisa ser maior que zero')
    income=str(d.get('income_type','')).strip().lower()
    if income not in ('stable','variable'): p.append('income_type ausente (stable/variable): a meta muda conforme a renda')
    minimum=6 if income=='variable' else 3
    if target<minimum: p.append(f'meta de {target:g} meses abaixo do piso de {minimum} para renda {"variavel" if income=="variable" else "estavel"}')
    if target>12: p.append(f'meta de {target:g} meses acima de 12: dinheiro parado demais tambem e decisao, nao padrao')
    goal=essential*target; remaining=max(goal-saved,0)
    if remaining>0 and contrib<=0: p.append('falta guardar, mas o aporte mensal e zero: plano sem aporte nao chega')
    months=math.ceil(remaining/contrib) if contrib>0 and remaining>0 else 0
    claimed=d.get('claimed_months_to_goal')
    if claimed is None: p.append('claimed_months_to_goal ausente: sem prazo declarado nao da para conferir a conta')
    elif int(claimed)!=months: p.append(f'prazo declarado de {claimed} meses nao bate com a conta: faltam R$ {remaining:.2f} a R$ {contrib:.2f}/mes = {months} meses')
    if not d.get('separate_account'): p.append('reserva misturada com o dinheiro do dia a dia some sem perceber; conta separada')
    if str(d.get('where_kept','')).strip().lower() not in ('daily_liquidity','savings','checking_separate'):
        p.append('where_kept precisa ser liquidez diaria/poupanca/conta separada: emergencia nao pode esperar vencimento')
    if saved>goal and goal>0: p.append(f'ja guardado R$ {saved:.2f} acima da meta R$ {goal:.2f}: o excedente precisa de destino decidido')
    return finish(p,f"meta R$ {goal:.2f} ({target:g} meses x R$ {essential:.2f}), faltam R$ {remaining:.2f}, chega em {months} mes(es)")
if __name__=='__main__': raise SystemExit(main())
