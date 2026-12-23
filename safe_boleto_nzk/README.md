# ⚫🟢 safe_boleto_nzk — FREE

**Check the boleto before paying; the payee on screen decides.**

**EN:** A free, tested skill for personal security and money. It checks before you act: the good case passes with numbers, the bad case fails with named reasons, the subtle trap gets caught, and empty input fails clean instead of pretending.

**PT:** Skill gratuita e testada de segurança e dinheiro pessoal: boleto conferido antes de pagar, beneficiário na tela manda. Ela confere antes: o caso bom passa com números, o ruim reprova com motivos nomeados, o erro escondido é pego e a entrada vazia reprova limpo, sem fingir que conferiu.

## Try it / Teste

```bash
python3 scripts/qc.py examples/good.json
python3 scripts/qc.py examples/subtle.json
```

Open `examples/demo.html` in a browser for a one-tap visual demo. / Abra `examples/demo.html` no navegador para ver a demonstração com um toque.

**Honest limit / Limite honesto:** confere os dados declarados da tela e da linha; nao acessa seu banco nem prova sozinha que a cobranca existe. Na duvida, confirme pelo canal oficial da empresa, nunca pelo contato que mandou o boleto.

**You get / Você recebe:** `SKILL.md` para colar na sua IA, o conferidor em Python sem dependências, exemplos bom/ruim/sutil/vazio e demonstração visual. MIT license. / Licença MIT.

Made by **Obsidian Skills / willynzk** ⚫🟢
