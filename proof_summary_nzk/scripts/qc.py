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

import re,unicodedata
def norm(s):
    s=unicodedata.normalize('NFKD',str(s)).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9%.,]+',' ',s).strip()
def nums(s):return set(re.findall(r'\d+(?:[.,]\d+)?%?',str(s)))
def main():
    d,code=load()
    if d is None:return code
    p=[]; sections=d.get('sections'); claims=d.get('claims'); unknowns=d.get('unknowns',[])
    if not str(d.get('source_title','')).strip():p.append('source_title ausente')
    if not isinstance(sections,list) or not sections:return finish(p+['sections vazio: resumo sem fonte'],'')
    sec={}
    for s in sections:
        if not isinstance(s,dict) or not str(s.get('id','')).strip() or len(str(s.get('text','')).strip())<30:p.append('secao sem id ou texto suficiente')
        else:
            sid=str(s['id']).strip()
            if sid in sec:p.append(f'secao duplicada: {sid}')
            sec[sid]=str(s['text'])
    if not isinstance(claims,list) or not claims:p.append('claims vazio: resumo sem afirmacao conferivel')
    else:
        used=set()
        for i,c in enumerate(claims,1):
            if not isinstance(c,dict):p.append(f'afirmacao {i}: formato invalido');continue
            text=str(c.get('text','')).strip(); sid=str(c.get('source_section','')).strip(); quote=str(c.get('quote','')).strip()
            if len(text)<15:p.append(f'afirmacao {i}: curta ou vaga')
            if sid not in sec:p.append(f'afirmacao {i}: secao de fonte inexistente: {sid or "vazia"}');continue
            used.add(sid)
            if len(quote)<20 or norm(quote) not in norm(sec[sid]):p.append(f'afirmacao {i}: citacao nao encontrada na secao {sid}')
            extra=nums(text)-nums(sec[sid])
            if extra:p.append(f"afirmacao {i}: numero sem apoio na fonte: {', '.join(sorted(extra))}")
            if c.get('confidence') not in {'alta','media','baixa'}:p.append(f'afirmacao {i}: confianca ausente ou invalida')
        key=[str(s.get('id')) for s in sections if isinstance(s,dict) and s.get('key')]
        missing=[k for k in key if k not in used]
        if missing:p.append('secao importante fora do resumo: '+', '.join(missing))
    if unknowns and not isinstance(unknowns,list):p.append('unknowns deve ser lista')
    return finish(p,f"{len(claims or [])} afirmacoes ancoradas em {len(sec)} secoes da fonte; {len(unknowns or [])} desconhecidos declarados")
if __name__=='__main__':raise SystemExit(main())
