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
STAGES={'recebido','separando','enviado','saiu_para_entrega','entregue','atrasado','cancelado'}
VAGUE=['em breve','logo logo','em andamento','sendo processado','aguarde','qualquer novidade avisamos']
def parse(s):
    try: return datetime.fromisoformat(str(s).replace('Z','+00:00'))
    except Exception: return None
def main():
    d,code=load()
    if d is None: return code
    rows=d.get('orders'); now=parse(d.get('now')); p=[]
    if not isinstance(rows,list) or not rows: return finish(['orders vazio: nenhum pedido foi conferido'],'')
    if now is None: p.append('now ausente ou invalido')
    seen=set()
    for i,o in enumerate(rows,1):
        if not isinstance(o,dict): p.append(f'pedido {i}: formato invalido'); continue
        oid=str(o.get('id','')).strip(); stage=str(o.get('stage','')).strip().lower()
        msg=str(o.get('message','')).strip(); promised=parse(o.get('promised_at')) if o.get('promised_at') else None
        nxt=parse(o.get('next_update_at')) if o.get('next_update_at') else None
        if not oid or oid in seen: p.append(f'pedido {i}: id ausente ou duplicado')
        seen.add(oid)
        if stage not in STAGES: p.append(f'{oid}: etapa invalida: {stage or "vazia"}')
        if len(msg)<20: p.append(f'{oid}: mensagem curta demais para explicar o status')
        low=msg.lower()
        for v in VAGUE:
            if v in low: p.append(f'{oid}: mensagem vaga ("{v}") sem data nem proximo passo')
        if stage in {'enviado','saiu_para_entrega'} and not str(o.get('tracking','')).strip():
            p.append(f'{oid}: etapa {stage} sem codigo de rastreio para o cliente acompanhar')
        if stage not in {'entregue','cancelado'}:
            if promised is None: p.append(f'{oid}: sem data prometida declarada')
            if nxt is None: p.append(f'{oid}: sem data da proxima atualizacao; cliente fica no escuro')
            elif now and nxt<now: p.append(f'{oid}: proxima atualizacao ja venceu e ninguem avisou')
            if promised and now and promised<now and stage!='atrasado':
                p.append(f'{oid}: data prometida ja passou, mas etapa nao diz atrasado')
        if stage=='atrasado' and not str(o.get('delay_reason','')).strip():
            p.append(f'{oid}: atrasado sem motivo declarado para o cliente')
    return finish(p,f"{len(rows)} pedidos com status claro, data prometida e proxima atualizacao")
if __name__=='__main__': raise SystemExit(main())
