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

import re, unicodedata
def norm(s):
    s=unicodedata.normalize('NFKD',str(s or '')).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9]','',s)
def digits(s): return re.sub(r'\D','',str(s or ''))
def main():
    d,code=load()
    if d is None: return code
    rows=d.get('boletos'); p=[]
    if not isinstance(rows,list) or not rows: return finish(['boletos vazio: nenhum boleto foi conferido'],'')
    for i,b in enumerate(rows,1):
        if not isinstance(b,dict): p.append(f'boleto {i}: formato invalido'); continue
        bid=str(b.get('id','')).strip() or f'boleto {i}'
        exp=str(b.get('expected_beneficiary','')).strip(); scr=str(b.get('screen_beneficiary','')).strip()
        if not exp or not scr: p.append(f'{bid}: falta beneficiario esperado ou o da tela do banco; sem comparar os dois nao da para pagar')
        elif norm(exp)!=norm(scr): p.append(f'{bid}: quem recebe na tela do banco ("{scr}") nao e quem voce espera pagar ("{exp}"); nao pague')
        ed,sd=digits(b.get('expected_document')),digits(b.get('screen_document'))
        if len(ed) not in (11,14) or len(sd) not in (11,14): p.append(f'{bid}: CPF/CNPJ esperado ou da tela ausente/incompleto')
        elif ed!=sd: p.append(f'{bid}: documento de quem recebe difere do esperado em pelo menos um digito; nome parecido nao basta')
        try: ea=float(b.get('expected_amount')); sa=float(b.get('screen_amount'))
        except Exception: ea=sa=None; p.append(f'{bid}: valor esperado ou da tela ausente')
        if ea is not None and abs(ea-sa)>0.005: p.append(f'{bid}: valor da tela R$ {sa:.2f} difere do combinado R$ {ea:.2f}')
        if not str(b.get('due_date','')).strip() or str(b.get('due_date'))!=str(b.get('screen_due_date','')):
            p.append(f'{bid}: vencimento da tela nao bate com o combinado')
        line=digits(b.get('digitable_line'))
        if len(line)!=47: p.append(f'{bid}: linha digitavel com {len(line)} digitos, o boleto bancario tem 47')
        else:
            if line[3]!='9': p.append(f'{bid}: quarto digito da linha e {line[3]}, nao 9 (real)')
            printed=digits(b.get('printed_bank_code'))
            if printed and line[:3]!=printed.zfill(3): p.append(f'{bid}: linha comeca com banco {line[:3]}, mas o boleto impresso mostra banco {printed}')
            encoded=int(line[-10:])/100
            if ea is not None and abs(encoded-ea)>0.005: p.append(f'{bid}: valor escondido no fim da linha e R$ {encoded:.2f}, nao R$ {ea:.2f}; linha adulterada ou boleto de outra cobranca')
        if not (b.get('found_in_dda') or b.get('official_channel')):
            p.append(f'{bid}: boleto nao confirmado no DDA do banco nem vindo do canal oficial; mensagem solta nao prova cobranca')
    return finish(p,f"{len(rows)} boleto(s) com beneficiario, documento, valor, vencimento e linha conferidos antes de pagar")
if __name__=='__main__': raise SystemExit(main())
