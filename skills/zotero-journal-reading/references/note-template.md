# Reading-note rules and template

Read this file whenever the task creates or assesses an individual journal-item note.

## Source disclosure

Start every research-article note with bibliographic identification and one of these labels:

- `Fonte lida: versão publicada integral.`
- `Fonte lida: versão aberta de autor/repositório.`
- `Fonte lida: HTML integral oficial.`
- `Fonte disponível: apenas o abstract oficial; reproduzido verbatim abaixo.`

For an open version, immediately state whether material divergence from the final publisher record was detected. Do not silently combine facts from different versions.

## Research article with full text

The note itself is the summary. Do not add a second generic synopsis unless the user requests one.

```markdown
# Resumo analítico — Autor(es) (ano)

**Paper:** referência curta e DOI.

**Fonte lida:** classe, version/date when relevant, and divergence disclosure.

## 1. Núcleo do paper

### Pergunta de pesquisa
What problem or puzzle does the paper address?

### Argumento e mecanismo
What is the central claim, and what mechanism explains it?

### Desenho de pesquisa
What data, cases, methods, measurement strategy, or identification strategy are used?

### Principais achados
What does the evidence actually establish? Distinguish descriptive association, mechanism evidence, and causal identification.

### Contribuição
What does the paper add to political science, and why should scholars care?

### Evidência-chave
Which figure, table, estimate, case comparison, or empirical result best captures the contribution? Include page or identifier when available.

### Novidade e dificuldade
What makes the question, data, theory, measurement, method, or setting distinctive and difficult?

### Limitações
Where are the argument, measurement, design, mechanism test, or generalizability weaker?

## 2. Contribuição para a literatura

### Lacuna da literatura
What existing work does not explain, test, or observe adequately?

### Contribuição central
What exactly is added: theory, mechanism, finding, data, measurement, identification, or scope condition?

### Relação com trabalhos anteriores
Does the paper challenge, extend, reconcile, qualify, or strengthen prior arguments?

### Por que cientistas políticos deveriam se importar
How should the finding change beliefs or future research?

### Novidade versus execução
Does the contribution arise from the question, theory, data, method, setting, or their combination?

### O que os autores reivindicam versus o que o paper efetivamente entrega
Separate the authors' contribution claim from the strongest defensible conclusion supported by the evidence.

### Força da contribuição
Is the contribution incremental, substantively important, or field-shifting? Calibrate the judgment.
```

Do not merely repeat the introduction. Use results, tables/figures, methods, conclusion, and limitations. If a mechanism is consistent with the evidence but not directly measured, say so.

## Abstract-only item

When no full text or legitimate open version is available, create only:

```markdown
# Abstract do paper — verbatim

**Paper:** reference and DOI.

**Fonte:** official publisher or DOI page, with access date.

> Exact abstract text.
```

Do not append inferred research design, findings, contribution, or limitations. The note kind in the final manifest must be `abstract_verbatim`.

## Review and other non-research items

- `review`: no separate note by default. The review is the reading.
- `editorial`, `correction`, `introduction`, `other`: no analytical note by default.

If the user explicitly requests a note for one of these types, label its genre and do not force it into the research-article template.
