# ⚫🟢 clear_orderstatus_nzk — FREE

![clear_orderstatus_nzk](assets/hero.png)

**Clear order status, no vague "soon".**

**EN:** A free, tested skill for shop and customer service work. It checks the work before delivery: the good case passes with numbers, the bad case fails with named reasons, the subtle trap gets caught, and empty input fails clean instead of pretending.

**PT:** Skill gratuita e testada para loja e atendimento: status do pedido claro, sem "em breve". Ela confere antes da entrega: o caso bom passa com números, o ruim reprova com motivos nomeados, o erro escondido é pego e a entrada vazia reprova limpo, sem fingir que conferiu.

## Try it / Teste

```bash
python3 scripts/qc.py examples/good.json
python3 scripts/qc.py examples/subtle.json
```

Open `examples/demo.html` in a browser for a one-tap visual demo. / Abra `examples/demo.html` no navegador para ver a demonstração com um toque.

**Honest limit / Limite honesto:** a skill confere o status declarado; não rastreia transportadora nem confirma se o pacote está mesmo onde o texto diz.

**You get / Você recebe:** `SKILL.md` para colar na sua IA, o conferidor em Python sem dependências, exemplos bom/ruim/sutil/vazio e demonstração visual. MIT license. / Licença MIT.

Made by **Obsidian Skills / willynzk** ⚫🟢
