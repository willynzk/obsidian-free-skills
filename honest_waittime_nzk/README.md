# ⚫🟢 honest_waittime_nzk — FREE

![honest_waittime_nzk](assets/hero.png)

**Honest wait time that matches the queue math.**

**EN:** A free, tested skill for shop and customer service work. It checks the work before delivery: the good case passes with numbers, the bad case fails with named reasons, the subtle trap gets caught, and empty input fails clean instead of pretending.

**PT:** Skill gratuita e testada para loja e atendimento: tempo de espera honesto, conta da fila bate. Ela confere antes da entrega: o caso bom passa com números, o ruim reprova com motivos nomeados, o erro escondido é pego e a entrada vazia reprova limpo, sem fingir que conferiu.

## Try it / Teste

```bash
python3 scripts/qc.py examples/good.json
python3 scripts/qc.py examples/subtle.json
```

Open `examples/demo.html` in a browser for a one-tap visual demo. / Abra `examples/demo.html` no navegador para ver a demonstração com um toque.

**Honest limit / Limite honesto:** a skill confere os números declarados da fila; não mede a fila real nem prevê imprevisto no atendimento.

**You get / Você recebe:** `SKILL.md` para colar na sua IA, o conferidor em Python sem dependências, exemplos bom/ruim/sutil/vazio e demonstração visual. MIT license. / Licença MIT.

Made by **Obsidian Skills / willynzk** ⚫🟢
