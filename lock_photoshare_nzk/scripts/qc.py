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

def main():
    d,code=load()
    if d is None: return code
    rows=d.get('photos'); p=[]
    if not isinstance(rows,list) or not rows: return finish(['photos vazio: nenhuma foto foi conferida'],'')
    for i,f in enumerate(rows,1):
        if not isinstance(f,dict): p.append(f'foto {i}: formato invalido'); continue
        fid=str(f.get('id','')).strip() or f'foto {i}'
        dest=str(f.get('destination','')).strip().lower()
        if dest not in ('public','private','trusted'): p.append(f'{fid}: destino invalido (public/private/trusted)'); continue
        if f.get('gps_present') and not f.get('gps_removed'):
            p.append(f'{fid}: foto carrega localizacao GPS e ela nao foi removida; quem recebe o arquivo sabe onde foi tirada')
        if dest=='public':
            if f.get('device_serial_present'): p.append(f'{fid}: numero de serie do aparelho ainda no arquivo publico')
            if f.get('original_file_sent') and (f.get('gps_present') or f.get('device_serial_present')):
                p.append(f'{fid}: arquivo original enviado para publico com metadado dentro; exporte uma copia limpa')
            for key,label in [('visible_document','documento visivel'),('visible_plate','placa visivel'),('visible_address','endereco/numero da casa visivel'),('visible_screen','tela com dado pessoal visivel')]:
                if f.get(key): p.append(f'{fid}: {label} na foto publica; metadado limpo nao salva o que a imagem mostra')
            if f.get('people_present') and not f.get('people_permission'):
                p.append(f'{fid}: gente na foto publica sem permissao declarada')
    return finish(p,f"{len(rows)} foto(s) conferidas: sem GPS escondido, sem documento/placa/endereco a mostra")
if __name__=='__main__': raise SystemExit(main())
