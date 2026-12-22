# ⚫🟢 clear_week_nzk — FREE

![clear_week_nzk](assets/hero.png)

**A clear week, with no fake green status.**

**EN:** A free, tested skill to conferir o resumo da semana: entrega com prova, próximo passo concreto, dono, prazo, bloqueio e conta da variação. It checks the work before delivery: the good case passes with numbers, the bad case fails with named reasons, the subtle trap gets caught, and empty input fails clean instead of pretending.

**PT:** Skill gratuita e testada para conferir o resumo da semana: entrega com prova, próximo passo concreto, dono, prazo, bloqueio e conta da variação. Ela confere antes da entrega: o caso bom passa com números, o ruim reprova com motivos nomeados, o erro escondido é pego e a entrada vazia reprova limpo, sem fingir que conferiu.

## Try it / Teste

```bash
python3 scripts/qc.py examples/good.json
python3 scripts/qc.py examples/subtle.json
```

Open `examples/demo.html` in a browser for a one-tap visual demo. / Abra `examples/demo.html` no navegador para ver a demonstração com um toque.

**Honest limit / Limite honesto:** confere consistência e prova declarada; não audita a fonte original nem sabe se a meta era ambiciosa.

**You get / Você recebe:** `SKILL.md` para colar na sua IA, o conferidor em Python sem dependências, exemplos bom/ruim/sutil/vazio e demonstração visual. MIT license. / Licença MIT.

Made by **Obsidian Skills / willynzk** ⚫🟢
