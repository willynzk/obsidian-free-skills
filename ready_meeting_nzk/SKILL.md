# ready_meeting_nzk

Reunião pronta antes de começar. Esta skill serve para conferir objetivo, pauta com minutos e dono, margem de folga, participantes com papel e decisão com opções antes da reunião.

Exemplo concreto: reunião de 45 minutos com pauta de 35 e margem de 5 passa; pauta que ocupa tudo reprova mesmo sem passar do relógio.

## Como usar

1. Peça para a IA montar a entrada em JSON seguindo os exemplos da pasta `examples/`.
2. Rode o conferidor antes de entregar:

```bash
python3 scripts/qc.py examples/good.json
```

3. Se reprovar, corrija o motivo nomeado e rode de novo. Nunca apague o problema do papel só para passar.

Saída: `PASSOU` com números quando está consistente; `REPROVOU` com cada motivo nomeado quando não está. Entrada vazia ou errada reprova limpo, sem inventar resultado.

## Fonte e licença

Demanda do tipo de tarefa conferida em listas públicas de skills de escritório/produtividade em 2026-12-21. Método, regras, textos e script são próprios, escritos do zero, usando só a biblioteca padrão do Python, sem chave e sem custo. Nada de código, texto ou arquivo de terceiro foi copiado. Licença MIT: pode usar, copiar e adaptar mantendo o crédito.

## Limite (dito na cara)

A skill confere o preparo declarado; não garante que as pessoas compareçam nem que a decisão escolhida seja a melhor. Ela confere o que foi declarado na entrada; declaração falsa com formato perfeito continua sendo declaração falsa.

## Teste

- **Bom** (`examples/good.json`): caso certo e completo → passa com números.
- **Ruim** (`examples/bad.json`): erros óbvios e vários ao mesmo tempo → reprova nomeando cada um.
- **Sutil** (`examples/subtle.json`): erro escondido em caso quase perfeito → reprova pelo detalhe.
- **Vazio** (`examples/empty.json`): `{}` → reprova limpo, sem dizer que conferiu o que não existe.
