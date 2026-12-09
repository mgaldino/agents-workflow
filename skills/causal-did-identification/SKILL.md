---
name: causal-did-identification
description: Auditar identificação causal em DiD e métodos de painel relacionados, com foco nas hipóteses e no contrafactual.
---

# Causal DiD Identification

Avalie a estratégia de identificação causal antes de discutir estimadores ou erros-padrão. Separe sempre: suposição de identificação, evidência disponível, teste/diagnóstico possível, e o que permanece não testável.

## Clarificação inicial (quando necessária)

Se faltar contexto, pergunte apenas o necessário; se o material já responder, prossiga diretamente:

- Qual é o tratamento, unidade, período, outcome e estimando causal?
- O tratamento é binário, contínuo, reversível, escalonado, antecipável ou com intensidade?
- Quem compõe o grupo de comparação ou donor pool?
- Há risco de spillovers, interferência, attrition, mudança de composição ou outcomes manipuláveis?
- O objetivo final é revisar um paper, escolher desenho, auditar código, ou responder a parecerista?

Se o material já responder essas perguntas, declare as respostas inferidas e prossiga.

## Workflow

1. Reconstrua o desenho: unidades, tempo, adoção, exposição, outcome, janela pré/pós, estimando, comparação relevante.
2. Classifique o desenho: DiD 2x2, DiD escalonado, event study, repeated cross-section, dose contínua, SDiD, SCM, generalized synthetic control, factor model, matrix completion, panel matching, ou híbrido.
3. Liste as suposições necessárias: parallel trends, conditional parallel trends, no anticipation, SUTVA/no spillovers, estabilidade de composição, common shocks, overlap/support, donor pool não contaminado, pre-treatment fit, estabilidade de fatores latentes, e validade de medida.
4. Distingua o verificável do não verificável. Pre-trends, placebo timing, placebo outcomes, covariate balance, negative controls e leave-one-out diagnostics informam plausibilidade; não provam identificação.
5. Avalie ameaça por ameaça. Para cada ameaça, diga se afeta identificação, escopo, poder estatístico, validade de medida ou interpretação substantiva.
6. Proponha análises adicionais apenas se elas puderem aumentar a credibilidade ou delimitar o claim causal.

## Método por família

- **DiD 2x2**: avalie parallel trends substantiva, não só visual; cheque shocks coincidentes, composição, antecipação, e sensibilidade a janelas.
- **DiD escalonado/event study**: defina ATT(g,t) ou estimando agregado; trate heterogeneidade de efeitos e comparações proibidas como problema central de desenho.
- **SDiD/SCM**: avalie se o donor pool é plausível, não tratado e no suporte; examine fit pré-tratamento, escolha de predictors, balanceamento temporal, leave-one-out e placebo-in-space.
- **Factor models/generalized synthetic control**: avalie se fatores latentes estáveis são plausíveis, se há T pré suficiente, e se tratamento não muda a estrutura de fatores.
- **Tratamento contínuo/intensidade**: explicite dose, contraste causal e curva dose-resposta; paralelismo para doses não é o mesmo que DiD binário.

## Sinais de alerta

- Claim causal forte baseado só em não significância de pre-trends.
- Controles pós-tratamento usados para "limpar" mecanismos ou heterogeneidade contemporânea.
- Donor pool com unidades afetadas indiretamente pelo tratamento.
- Mudança de outcome, denominador, cobertura da amostra ou composição exatamente no tratamento.
- Event-study com baseline mal escolhido, todos tratados em certos períodos, ou mistura de cohorts incompatíveis.
- SCM/SDiD com fit pré-tratamento ruim tratado como detalhe de estimação, quando é ameaça de identificação.

## Output

Produza um parecer em Markdown:

```markdown
# Parecer de identificação causal

## Desenho reconstruído
## Causal claim e estimando
## Mapa das suposições
| Suposição | Evidência disponível | Diagnóstico possível | Status | Implicação |
## Diagnósticos recomendados
## Ameaças críticas
## Revisões necessárias para sustentar o claim
## Veredito
[Crível / crível com ressalvas / frágil / não identificado]
```

Para localizar literatura por questão metodológica, consulte [as referências](references/method-library.md).
