# safe_boleto_nzk

Boleto conferido antes de pagar, beneficiário na tela manda. Esta skill serve para confere o boleto antes de pagar: quem recebe na tela do banco tem que ser quem voce espera, com documento, valor, vencimento e o valor escondido no fim da linha digitavel batendo, e cobranca confirmada no DDA ou canal oficial.

Exemplo concreto: boleto com logo e valor certos, mas beneficiario de outra empresa na tela do banco: reprova antes da senha, que e onde o golpe do boleto falso aparece.

## Como usar

1. Peça para a IA montar a entrada em JSON seguindo os exemplos da pasta `examples/`.
2. Rode o conferidor antes de entregar:

```bash
python3 scripts/qc.py examples/good.json
```

3. Se reprovar, corrija o motivo nomeado e rode de novo. Nunca apague o problema do papel só para passar.

Saída: `PASSOU` com números quando está consistente; `REPROVOU` com cada motivo nomeado quando não está. Entrada vazia ou errada reprova limpo, sem inventar resultado.

## Fonte e licença

Orientacoes publicas da Febraban sobre boleto falso (conferir beneficiario e CNPJ na tela, codigo do banco nos 3 primeiros digitos, DDA) conferidas em 2026-12-23; metodo, regras e script proprios do zero, sem copiar texto ou codigo. Licenca MIT.

## Limite (dito na cara)

confere os dados declarados da tela e da linha; nao acessa seu banco nem prova sozinha que a cobranca existe. Na duvida, confirme pelo canal oficial da empresa, nunca pelo contato que mandou o boleto.

## Teste

- **Bom** (`examples/good.json`): caso certo e completo → passa com números.
- **Ruim** (`examples/bad.json`): erros óbvios e vários ao mesmo tempo → reprova nomeando cada um.
- **Sutil** (`examples/subtle.json`): erro escondido em caso quase perfeito → reprova pelo detalhe.
- **Vazio** (`examples/empty.json`): `{}` → reprova limpo, sem dizer que conferiu o que não existe.
