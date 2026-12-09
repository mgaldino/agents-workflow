# Workflow de IA para pesquisa e ensino

Uso Codex e Claude Code na pesquisa em ciência política e economia política internacional e na preparação de materiais de ensino. Organizo tarefas recorrentes em *skills*. Cada uma reúne instruções para um procedimento, com referências e scripts quando necessários. Este repositório traz uma seleção que pode ser usada nos dois ambientes. [Visão geral no meu site](https://mgaldino.github.io/ai-workflow/).

## Como trabalho

- **Escopo e retomada.** Defino o resultado esperado e a versão dos arquivos. Em tarefas longas, registro no projeto as decisões, as verificações e o próximo passo.
- **Revisão de manuscritos.** Em textos complexos, registro o argumento, suas hipóteses e suas evidências com remissões ao manuscrito. Quando a revisão pede leitores independentes, confiro os achados no texto e nos resultados antes de decidir quais correções aplicar.
- **Análise reproduzível.** Uso principalmente R para análise de dados e mantenho os cálculos em scripts separados do manuscrito. Documento a procedência dos dados e confiro as tabelas e figuras contra os resultados que as geraram.
- **Modelos formais.** Verifico as condições de equilíbrio e as provas. Quando formalizo um resultado em Lean, confiro a correspondência entre o enunciado do artigo e o enunciado formal e verifico a compilação da prova.

## Skills de pesquisa

| Quando usar | Skill |
| --- | --- |
| Preparar uma revisão de manuscrito complexo com uma leitura verificável do argumento | [`argument-fidelity-gate`](skills/argument-fidelity-gate/SKILL.md) |
| Conferir cada apontamento de um parecer contra o texto, o código ou os resultados citados | [`adjudicate-review`](skills/adjudicate-review/SKILL.md) |
| Revisar a estratégia causal de um estudo com diferenças em diferenças (DiD) | [`causal-did-review`](skills/causal-did-review/SKILL.md) |
| Examinar hipóteses de identificação, a escolha do estimador ou a inferência de um estudo | [`causal-did-identification`](skills/causal-did-identification/SKILL.md), [`causal-did-estimation`](skills/causal-did-estimation/SKILL.md) e [`causal-did-inference`](skills/causal-did-inference/SKILL.md) |
| Revisar um estudo que usa diferenças em diferenças sintéticas (SDiD) | [`sdid-review`](skills/sdid-review/SKILL.md) |
| Conferir resultados de equilíbrio e provas em teoria dos jogos | [`game-theory-audit`](skills/game-theory-audit/SKILL.md) |
| Escolher como apresentar resultados formais, com atenção a enunciados, exemplos, figuras e provas | [`formal-model-presentation`](skills/formal-model-presentation/SKILL.md) |
| Rastrear uma orientação que pode explicar a repetição de um comportamento já corrigido | [`rastrear-regra`](skills/rastrear-regra/SKILL.md) |

## Skills de ensino

Crie ou atualize um site navegável a partir do programa vigente de uma disciplina. A skill inclui um gerador em Python 3 e um modelo com mapa de aulas e tópicos, dependências entre conceitos e atividades práticas. [`site-programa-curso`](skills/site-programa-curso/SKILL.md).

## Usar no seu projeto

1. Baixe ou clone este repositório e escolha as skills no catálogo. Copie a pasta inteira de cada skill selecionada a partir de [`skills/`](skills/), incluindo seus arquivos de apoio.
2. Na raiz do **seu projeto**, coloque as pastas em `.agents/skills/` para o Codex ou em `.claude/skills/` para o Claude Code. [Documentação do Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) e [documentação do Claude Code](https://code.claude.com/docs/en/skills#choose-where-skills-load).
3. Ao abrir o projeto no assistente, indique o nome da skill, o arquivo a analisar e o resultado que espera. Por exemplo, no Codex, `Use $game-theory-audit para verificar a Proposição 2 de paper.tex e localizar cada passo da prova.` No Claude Code, use `/game-theory-audit` com o mesmo pedido.

Para a revisão completa de DiD, copie `causal-did-review` e os três módulos de identificação, estimação e inferência. Para adjudicar achados que dependem de um contrato do argumento, copie também `argument-fidelity-gate`. Os scripts de validação desses dois pacotes usam Python 3.

As pastas [`skills-docs/`](skills-docs/) e [`rules-docs/`](rules-docs/) reúnem materiais da versão inicial do workflow.
