# clear_subscription_nzk

Assinatura esquecida aparece antes de renovar. Esta skill serve para lista as assinaturas e pega o vazamento: total mensal de verdade (plano anual dividido por 12), assinatura sem uso mantida sem motivo, teste gratis acabando sem decisao, preco que subiu sem aceite e caminho de cancelamento anotado.

Exemplo concreto: streaming de R$ 39,90 sem abrir ha 90 dias marcado como manter, sem motivo: reprova nomeando o vazamento de R$ 478,80 por ano.

## Como usar

1. Peça para a IA montar a entrada em JSON seguindo os exemplos da pasta `examples/`.
2. Rode o conferidor antes de entregar:

```bash
python3 scripts/qc.py examples/good.json
```

3. Se reprovar, corrija o motivo nomeado e rode de novo. Nunca apague o problema do papel só para passar.

Saída: `PASSOU` com números quando está consistente; `REPROVOU` com cada motivo nomeado quando não está. Entrada vazia ou errada reprova limpo, sem inventar resultado.

## Fonte e licença

Demanda comum de auditoria de assinaturas e testes gratis conferida em listas publicas de financas pessoais em 2026-12-23; metodo, regras e script proprios do zero. Licenca MIT.

## Limite (dito na cara)

confere a lista declarada; nao entra nas suas contas para descobrir assinatura que voce esqueceu de listar. A lista completa sai do extrato do cartao/banco.

## Teste

- **Bom** (`examples/good.json`): caso certo e completo → passa com números.
- **Ruim** (`examples/bad.json`): erros óbvios e vários ao mesmo tempo → reprova nomeando cada um.
- **Sutil** (`examples/subtle.json`): erro escondido em caso quase perfeito → reprova pelo detalhe.
- **Vazio** (`examples/empty.json`): `{}` → reprova limpo, sem dizer que conferiu o que não existe.
