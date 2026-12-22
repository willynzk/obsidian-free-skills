# ⚫🟢 zero_inbox_nzk — FREE

![zero_inbox_nzk](assets/hero.png)

**Inbox zero without losing what is urgent.**

**EN:** A free, tested skill to triar mensagens em responder, decidir, aguardar e arquivar, sem arquivar pergunta esperando resposta nem deixar prazo de 24 horas com prioridade baixa. It checks the work before delivery: the good case passes with numbers, the bad case fails with named reasons, the subtle trap gets caught, and empty input fails clean instead of pretending.

**PT:** Skill gratuita e testada para triar mensagens em responder, decidir, aguardar e arquivar, sem arquivar pergunta esperando resposta nem deixar prazo de 24 horas com prioridade baixa. Ela confere antes da entrega: o caso bom passa com números, o ruim reprova com motivos nomeados, o erro escondido é pego e a entrada vazia reprova limpo, sem fingir que conferiu.

## Try it / Teste

```bash
python3 scripts/qc.py examples/good.json
python3 scripts/qc.py examples/subtle.json
```

Open `examples/demo.html` in a browser for a one-tap visual demo. / Abra `examples/demo.html` no navegador para ver a demonstração com um toque.

**Honest limit / Limite honesto:** confere a triagem declarada; não lê a caixa sozinha, não envia resposta e não sabe se o remetente está dizendo a verdade.

**You get / Você recebe:** `SKILL.md` para colar na sua IA, o conferidor em Python sem dependências, exemplos bom/ruim/sutil/vazio e demonstração visual. MIT license. / Licença MIT.

Made by **Obsidian Skills / willynzk** ⚫🟢
