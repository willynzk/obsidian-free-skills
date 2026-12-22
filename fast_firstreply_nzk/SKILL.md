# fast_firstreply_nzk

Primeira resposta rápida, urgente não espera. Esta skill serve para confere se cada conversa de cliente recebeu a primeira resposta de uma pessoa dentro do teto da prioridade dela (urgente 15 min, alta 60, normal 240, baixa 1440), e pega a média bonita que esconde um urgente esquecido.

Exemplo concreto: quatro conversas com média de 40 minutos parecem ótimas, mas uma urgente esperou 3 horas sem responsável — reprova nomeando ela.

## Como usar

1. Peça para a IA montar a entrada em JSON seguindo os exemplos da pasta `examples/`.
2. Rode o conferidor antes de entregar:

```bash
python3 scripts/qc.py examples/good.json
```

3. Se reprovar, corrija o motivo nomeado e rode de novo. Nunca apague o problema do papel só para passar.

Saída: `PASSOU` com números quando está consistente; `REPROVOU` com cada motivo nomeado quando não está. Entrada vazia ou errada reprova limpo, sem inventar resultado.

## Fonte e licença

Demanda do tipo de tarefa conferida em listas públicas de skills de atendimento ao cliente em 2026-12-22. Método, regras, textos e script são próprios, escritos do zero, usando só a biblioteca padrão do Python, sem chave e sem custo. Nada de código, texto ou arquivo de terceiro foi copiado. Licença MIT: pode usar, copiar e adaptar mantendo o crédito.

## Limite (dito na cara)

A skill confere os horários declarados; não lê o WhatsApp nem o e-mail sozinha e não sabe se a resposta resolveu o problema. Ela confere o que foi declarado na entrada; declaração falsa com formato perfeito continua sendo declaração falsa.

## Teste

- **Bom** (`examples/good.json`): caso certo e completo → passa com números.
- **Ruim** (`examples/bad.json`): erros óbvios e vários ao mesmo tempo → reprova nomeando cada um.
- **Sutil** (`examples/subtle.json`): erro escondido em caso quase perfeito → reprova pelo detalhe.
- **Vazio** (`examples/empty.json`): `{}` → reprova limpo, sem dizer que conferiu o que não existe.
