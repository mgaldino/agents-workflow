---
name: causal-did-review
description: Revisar a estratégia causal de estudos DiD e painéis relacionados, coordenando identificação, estimação e inferência.
---

# Causal DiD Review

Orquestre um parecer causal completo em três módulos: identificação, estimação e inferência. O parecer deve dizer o que é crível, o que é apenas parcialmente verificável, quais escolhas estão erradas, e quais análises mínimas resolveriam os principais problemas.

## Clarificação inicial (quando necessária)

Se faltar contexto essencial, pergunte apenas o que impede a revisão; se o material já responder, prossiga diretamente:

- Qual é o arquivo principal: paper, relatório, métodos, script R, tabela ou replication package?
- Qual é o tratamento, outcome, unidade, período e claim causal?
- O usuário quer diagnóstico sem editar, implementação de reanálises, resposta a parecerista, ou plano metodológico?
- O objetivo de longo prazo é submissão, revisão de paper, defesa de identificação, ou escolha de método?

Se o material já responde, declare as respostas inferidas e prossiga.

## Pipeline

Para o parecer completo, use os três módulos abaixo. Instale as pastas deles junto com esta skill. Se um módulo estiver indisponível, indique a limitação e cubra a dimensão com o roteiro abaixo.

1. **Coleta mínima**: localize manuscrito, scripts, tabelas, dicionário de dados e outputs relevantes. Preserve dados brutos. Se o escopo incluir reexecução, identifique primeiro os alvos que produzem os resultados relevantes.
2. **Contrato do desenho**: reconstrua tratamento, outcome, unidade, tempo, estimando, método principal, amostra e claim causal em uma tabela curta.
3. **Módulo de identificação**: aplique o [módulo de identificação](../causal-did-identification/SKILL.md). Avalie suposições, diagnósticos, placebos, pre-trends, no anticipation, interference, donor pool e scope.
4. **Módulo de estimação**: aplique o [módulo de estimação](../causal-did-estimation/SKILL.md). Avalie estimador, controles, fixed effects, bad controls, transformações, exclusões, donor weights, tuning e implementação.
5. **Módulo de inferência**: aplique o [módulo de inferência](../causal-did-inference/SKILL.md). Avalie clusters, serial correlation, few treated units, bootstrap, placebo/permutation inference, equivalence tests e alternativa bayesiana.
6. **Síntese**: integre as três avaliações. Uma boa estimação não salva identificação ruim; erro-padrão sofisticado não resolve donor pool inválido; pre-trends não provam parallel trends.

Quando o usuário explicitamente pedir agentes paralelos ou delegação, rode os três módulos em agentes separados e sintetize. Sem autorização explícita para subagentes, execute os módulos sequencialmente no próprio contexto.

## Evidência e escopo

Classifique cada afirmação:

- **Verificável diretamente**: código, amostra, especificação, cluster, transformação, exclusão.
- **Parcialmente verificável**: pre-trends, placebo outcomes, covariate balance, donor fit, sensitivity to windows.
- **Não verificável diretamente**: parallel trends contrafactual, ausência completa de interference, estabilidade plena de fatores latentes.

Não use ausência de evidência contra uma suposição como evidência a favor dela. Recomende testes com poder e interpretação substantiva.

## Severidade

- **Crítico**: invalida ou muda o claim causal principal.
- **Major**: não invalida sozinho, mas pode alterar magnitude, significância, interpretação ou escopo.
- **Minor**: apresentação, documentação, ou robustez adicional sem mudar a conclusão central.

## Output

Produza um parecer em Markdown, em português ou inglês impecável conforme o documento:

```markdown
# Parecer causal: DiD e métodos relacionados

## Resumo executivo
## Contrato do desenho
| Item | Reconstrução |
## Veredito geral
[Crível / crível com ressalvas / frágil / não identificado]
## Matriz de problemas
| Severidade | Dimensão | Problema | Evidência | Correção mínima |
## Identificação
## Estimação
## Inferência
## Reanálises prioritárias
## Como reescrever o claim causal
## Próximos passos
```

Se estiver trabalhando em um repositório e o usuário pedir persistência, salve em `quality_reports/causal_did_review_YYYY-MM-DD.md`.

Para localizar literatura por questão metodológica, consulte [as referências](references/method-library.md).
