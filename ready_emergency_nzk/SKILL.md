# ready_emergency_nzk

Reserva de emergência com conta que fecha. Esta skill serve para confere o plano da reserva: meta em meses conforme a renda (piso de 3 meses estavel, 6 variavel), conta do prazo batendo com o aporte, dinheiro separado e com liquidez diaria.

Exemplo concreto: meta de R$ 12.000, ja guardados R$ 2.000, aporte de R$ 500: sao 20 meses, nao os 10 prometidos no plano — reprova mostrando a conta.

## Como usar

1. Peça para a IA montar a entrada em JSON seguindo os exemplos da pasta `examples/`.
2. Rode o conferidor antes de entregar:

```bash
python3 scripts/qc.py examples/good.json
```

3. Se reprovar, corrija o motivo nomeado e rode de novo. Nunca apague o problema do papel só para passar.

Saída: `PASSOU` com números quando está consistente; `REPROVOU` com cada motivo nomeado quando não está. Entrada vazia ou errada reprova limpo, sem inventar resultado.

## Fonte e licença

Regra classica de reserva de 3 a 6 meses de gasto essencial, conferida em guias publicos de financas pessoais em 2026-12-23; metodo e script proprios do zero. Licenca MIT.

## Limite (dito na cara)

confere a conta e a estrutura declaradas; nao escolhe investimento nem garante que o gasto essencial declarado esta completo. Sem orcamento real, a meta e chute.

## Teste

- **Bom** (`examples/good.json`): caso certo e completo → passa com números.
- **Ruim** (`examples/bad.json`): erros óbvios e vários ao mesmo tempo → reprova nomeando cada um.
- **Sutil** (`examples/subtle.json`): erro escondido em caso quase perfeito → reprova pelo detalhe.
- **Vazio** (`examples/empty.json`): `{}` → reprova limpo, sem dizer que conferiu o que não existe.
