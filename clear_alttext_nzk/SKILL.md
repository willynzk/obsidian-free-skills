# clear_alttext_nzk

Texto alternativo que descreve de verdade. Esta skill serve para confere o texto alternativo das imagens do post: imagem que informa tem descricao curta e util de ate 125 caracteres, decorativa fica vazia para nao virar ruido, clicavel diz para onde leva, grafico traz os numeros e imagem com texto transcreve o texto.

Exemplo concreto: legenda e texto alternativo iguais fazem quem usa leitor de tela ouvir a mesma frase duas vezes — reprova mesmo parecendo completo.

## Como usar

1. Peça para a IA montar a entrada em JSON seguindo os exemplos da pasta `examples/`.
2. Rode o conferidor antes de entregar:

```bash
python3 scripts/qc.py examples/good.json
```

3. Se reprovar, corrija o motivo nomeado e rode de novo. Nunca apague o problema do papel só para passar.

Saída: `PASSOU` com números quando está consistente; `REPROVOU` com cada motivo nomeado quando não está. Entrada vazia ou errada reprova limpo, sem inventar resultado.

## Fonte e licença

Demanda do tipo de tarefa conferida em listas públicas de skills de conteúdo e redes sociais em 2026-12-22. Método, regras, textos e script são próprios, escritos do zero, usando só a biblioteca padrão do Python, sem chave e sem custo. Nada de código, texto ou arquivo de terceiro foi copiado. Licença MIT: pode usar, copiar e adaptar mantendo o crédito.

## Limite (dito na cara)

A skill confere o texto declarado; nao enxerga a imagem para saber se a descricao e verdadeira. Ela confere o que foi declarado na entrada; declaração falsa com formato perfeito continua sendo declaração falsa.

## Teste

- **Bom** (`examples/good.json`): caso certo e completo → passa com números.
- **Ruim** (`examples/bad.json`): erros óbvios e vários ao mesmo tempo → reprova nomeando cada um.
- **Sutil** (`examples/subtle.json`): erro escondido em caso quase perfeito → reprova pelo detalhe.
- **Vazio** (`examples/empty.json`): `{}` → reprova limpo, sem dizer que conferiu o que não existe.
