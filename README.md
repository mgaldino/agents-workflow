# Workflow de IA para pesquisa e ensino

Uso Codex e Claude Code na pesquisa em ciência política e economia política internacional e na preparação de materiais de ensino. Organizo tarefas recorrentes em *skills*. Cada uma reúne instruções para um procedimento, com referências e scripts quando necessários. Este repositório traz uma seleção que pode ser usada nos dois ambientes. [Visão geral no meu site](https://mgaldino.github.io/ai-workflow/).

## Como trabalho

- **Escopo e retomada.** Defino o resultado esperado e a versão dos arquivos. Em tarefas longas, registro no projeto as decisões, as verificações e o próximo passo.
- **Revisão de manuscritos.** Em textos complexos, registro o argumento, suas hipóteses e suas evidências com remissões ao manuscrito. Quando a revisão pede leitores independentes, confiro os achados no texto e nos resultados antes de decidir quais correções aplicar.
- **Análise reproduzível.** Uso principalmente R para análise de dados e mantenho os cálculos em scripts separados do manuscrito. Documento a procedência dos dados e confiro as tabelas e figuras contra os resultados que as geraram.
- **Modelos formais.** Verifico as condições de equilíbrio e as provas. Quando formalizo um resultado em Lean, confiro a correspondência entre o enunciado do artigo e o enunciado formal e verifico a compilação da prova.

## Skills de pesquisa

### Manuscritos e literatura

| Quando usar | Skill |
| --- | --- |
| Preparar uma revisão de manuscrito complexo com uma leitura verificável do argumento | [`argument-fidelity-gate`](skills/argument-fidelity-gate/SKILL.md) |
| Conferir um apontamento de revisão contra o texto, o código ou os resultados citados | [`adjudicate-review`](skills/adjudicate-review/SKILL.md) |
| Avaliar contribuição, execução e exposição pelo framework Edmans | [`edmans-review`](skills/edmans-review/SKILL.md) |
| Examinar especificamente a contribuição de um artigo | [`edmans-contribution`](skills/edmans-contribution/SKILL.md) |
| Questionar argumentos, premissas e interpretações antes de circular um trabalho | [`devils-advocate`](skills/devils-advocate/SKILL.md) |
| Revisar gramática, ortografia e consistência preservando o estilo do autor | [`proofread`](skills/proofread/SKILL.md) |
| Conferir citações, entradas bibliográficas e referências cruzadas | [`validate-bib`](skills/validate-bib/SKILL.md) |
| Verificar afirmações factuais nas fontes que as sustentam | [`verify-claims`](skills/verify-claims/SKILL.md) |
| Reconstruir a motivação pela leitura dos trabalhos mais próximos | [`literature-gap`](skills/literature-gap/SKILL.md) |
| Reorganizar uma introdução acadêmica preservando argumento e evidência | [`rewrite-introduction`](skills/rewrite-introduction/SKILL.md) |
| Revisar e sintetizar uma literatura de pesquisa | [`lit-review`](skills/lit-review/SKILL.md) |
| Ler artigos e organizar notas de leitura em uma biblioteca Zotero | [`zotero-journal-reading`](skills/zotero-journal-reading/SKILL.md) |

### Dados, inferência e código

| Quando usar | Skill |
| --- | --- |
| Criar ou revisar gráficos de pesquisa com ggplot2 | [`ggplot-dataviz`](skills/ggplot-dataviz/SKILL.md) |
| Coletar dados e documentar como foram obtidos | [`data-collection`](skills/data-collection/SKILL.md) |
| Revisar código de análise em R ou Python | [`review-r`](skills/review-r/SKILL.md), [`review-python`](skills/review-python/SKILL.md) |
| Revisar a estratégia causal de um estudo com diferenças em diferenças (DiD) | [`causal-did-review`](skills/causal-did-review/SKILL.md) |
| Examinar hipóteses de identificação, a escolha do estimador ou a inferência de um estudo | [`causal-did-identification`](skills/causal-did-identification/SKILL.md), [`causal-did-estimation`](skills/causal-did-estimation/SKILL.md), [`causal-did-inference`](skills/causal-did-inference/SKILL.md) |
| Revisar um estudo que usa diferenças em diferenças sintéticas (SDiD) | [`sdid-review`](skills/sdid-review/SKILL.md) |

### Modelos formais e economia política

| Quando usar | Skill |
| --- | --- |
| Construir modelos estratégicos em ciência política ou relações internacionais | [`formal-game-theory-polisci`](skills/formal-game-theory-polisci/SKILL.md) |
| Avaliar a pergunta, as premissas e o mecanismo de um modelo | [`formal-model-design`](skills/formal-model-design/SKILL.md) |
| Resolver jogos dinâmicos verificando as dependências entre subjogos | [`solve-dynamic-games`](skills/solve-dynamic-games/SKILL.md) |
| Conferir resultados de equilíbrio e provas em teoria dos jogos | [`game-theory-audit`](skills/game-theory-audit/SKILL.md) |
| Escolher como apresentar proposições, exemplos, figuras e provas | [`formal-model-presentation`](skills/formal-model-presentation/SKILL.md) |
| Revisar notação, enunciados e escrita técnica de um modelo | [`formal-model-writing`](skills/formal-model-writing/SKILL.md) |
| Estruturar um artigo formal de relações internacionais e seus apêndices | [`formal-ir-outline`](skills/formal-ir-outline/SKILL.md) |
| Ajudar o autor a escrever e conferir uma explicação formal com as próprias palavras | [`formal-writing-tutor`](skills/formal-writing-tutor/SKILL.md) |
| Examinar questões de comércio, instituições e economia política internacional | [`ipe-expert`](skills/ipe-expert/SKILL.md) |

### Organização da pesquisa

| Quando usar | Skill |
| --- | --- |
| Consultar e atualizar o painel de projetos de pesquisa | [`dashboard`](skills/dashboard/SKILL.md) |
| Registrar versões de manuscritos em Git preservando os arquivos de trabalho | [`paper-version`](skills/paper-version/SKILL.md) |
| Rastrear uma orientação que pode explicar a repetição de um comportamento já corrigido | [`rastrear-regra`](skills/rastrear-regra/SKILL.md) |

## Skills de ensino

| Quando usar | Skill |
| --- | --- |
| Criar um site de disciplina a partir do programa vigente, com mapa de aulas e tópicos | [`site-programa-curso`](skills/site-programa-curso/SKILL.md) |
| Desenvolver ou ajustar interfaces acessíveis para materiais interativos | [`frontend-min`](skills/frontend-min/SKILL.md) |
| Revisar a sequência didática, a notação e o ritmo de slides | [`pedagogy-review`](skills/pedagogy-review/SKILL.md) |
| Conferir visualmente a legibilidade e a hierarquia de uma apresentação | [`visual-audit`](skills/visual-audit/SKILL.md) |
| Compilar materiais R Markdown para HTML ou PDF | [`compile-rmd`](skills/compile-rmd/SKILL.md) |

## Usar no seu projeto

1. Baixe ou clone este repositório e escolha as skills no catálogo. Copie a pasta inteira de cada skill selecionada a partir de [`skills/`](skills/), incluindo seus arquivos de apoio.
2. Na raiz do **seu projeto**, coloque as pastas em `.agents/skills/` para o Codex ou em `.claude/skills/` para o Claude Code. [Documentação do Codex](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) e [documentação do Claude Code](https://code.claude.com/docs/en/skills#choose-where-skills-load).
3. Ao abrir o projeto no assistente, indique o nome da skill, o arquivo a analisar e o resultado que espera. Por exemplo, no Codex, `Use $game-theory-audit para verificar a Proposição 2 de paper.tex e localizar cada passo da prova.` No Claude Code, use `/game-theory-audit` com o mesmo pedido.

Para a revisão completa de DiD, copie `causal-did-review` e os três módulos de identificação, estimação e inferência. Para adjudicar achados que dependem de um contrato do argumento, copie também `argument-fidelity-gate`. Os scripts de validação desses dois pacotes usam Python 3.

Os pacotes para instalação estão em [`skills/`](skills/). Os guias de contexto da primeira versão estão em [`rules-docs/`](rules-docs/).
