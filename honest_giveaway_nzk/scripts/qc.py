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
VAGUE=['premio surpresa','a criterio','equipe escolhe','melhor comentario','sorteio em breve']
def parse(s):
    try: return datetime.fromisoformat(str(s).replace('Z','+00:00'))
    except Exception: return None
def main():
    d,code=load()
    if d is None: return code
    rows=d.get('giveaways'); p=[]
    if not isinstance(rows,list) or not rows: return finish(['giveaways vazio: nenhum sorteio foi conferido'],'')
    for i,g in enumerate(rows,1):
        if not isinstance(g,dict): p.append(f'sorteio {i}: formato invalido'); continue
        gid=str(g.get('id','')).strip() or f'sorteio {i}'
        prize=str(g.get('prize','')).strip(); method=str(g.get('winner_method','')).strip(); low=(prize+' '+method).lower()
        start=parse(g.get('starts_at')); end=parse(g.get('ends_at')); announce=parse(g.get('winner_announce_at'))
        if len(prize)<10: p.append(f'{gid}: premio nao descrito com clareza')
        for v in VAGUE:
            if v in low: p.append(f'{gid}: regra vaga ("{v}"); participante nao sabe o que ganha nem como o ganhador sai')
        if start is None or end is None: p.append(f'{gid}: sem data de inicio ou de fim declarada')
        elif end<=start: p.append(f'{gid}: data de fim nao e depois do inicio')
        if announce is None: p.append(f'{gid}: sem data para anunciar o ganhador')
        elif end and announce<end: p.append(f'{gid}: ganhador anunciado antes do sorteio fechar')
        elif end and (announce-end).days>7: p.append(f'{gid}: ganhador so {(announce-end).days} dias depois do fim; teto de 7 dias para nao sumir com o resultado')
        actions=g.get('entry_actions')
        if not isinstance(actions,list) or not actions: p.append(f'{gid}: sem passos de participacao declarados')
        elif len(actions)>4: p.append(f'{gid}: {len(actions)} passos para participar; teto de 4, acima disso vira labirinto')
        if not str(g.get('eligibility','')).strip(): p.append(f'{gid}: sem dizer quem pode participar')
        if not str(g.get('sponsor','')).strip(): p.append(f'{gid}: sem responsavel pelo premio nomeado')
        if g.get('cost_to_enter') and not g.get('free_entry_option'):
            p.append(f'{gid}: participar custa e nao ha caminho gratuito declarado')
    return finish(p,f"{len(rows)} sorteios com premio, datas, metodo e responsavel claros")
if __name__=='__main__': raise SystemExit(main())
