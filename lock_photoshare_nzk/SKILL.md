# lock_photoshare_nzk

Foto compartilhada sem entregar seu endereço. Esta skill serve para confere a foto antes de compartilhar: localizacao GPS escondida no arquivo removida, numero de serie fora do arquivo publico, e nada de documento, placa, endereco ou tela com dado pessoal aparecendo na imagem.

Exemplo concreto: foto da fachada com GPS removido, mas placa do carro e numero da casa visiveis: reprova, porque metadado limpo nao salva o que a imagem mostra.

## Como usar

1. Peça para a IA montar a entrada em JSON seguindo os exemplos da pasta `examples/`.
2. Rode o conferidor antes de entregar:

```bash
python3 scripts/qc.py examples/good.json
```

3. Se reprovar, corrija o motivo nomeado e rode de novo. Nunca apague o problema do papel só para passar.

Saída: `PASSOU` com números quando está consistente; `REPROVOU` com cada motivo nomeado quando não está. Entrada vazia ou errada reprova limpo, sem inventar resultado.

## Fonte e licença

Guias publicos de privacidade de metadados EXIF/GPS em fotos conferidos em 2026-12-23; metodo, regras e script proprios do zero, sem copiar texto ou codigo. Licenca MIT.

## Limite (dito na cara)

confere o que foi declarado sobre o arquivo e a imagem; nao le os metadados reais nem enxerga a foto. Confira nas propriedades do arquivo e olhe a imagem antes de enviar.

## Teste

- **Bom** (`examples/good.json`): caso certo e completo → passa com números.
- **Ruim** (`examples/bad.json`): erros óbvios e vários ao mesmo tempo → reprova nomeando cada um.
- **Sutil** (`examples/subtle.json`): erro escondido em caso quase perfeito → reprova pelo detalhe.
- **Vazio** (`examples/empty.json`): `{}` → reprova limpo, sem dizer que conferiu o que não existe.
