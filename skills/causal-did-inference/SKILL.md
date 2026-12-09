---
name: causal-did-inference
description: Auditar inferência em DiD e painéis causais, incluindo dependência, clusters, poucos tratados e incerteza.
---

# Causal DiD Inference

Avalie se a incerteza reportada corresponde ao desenho de pesquisa, ao nível de atribuição do tratamento e ao número efetivo de unidades independentes. Não trate erro-padrão robusto genérico como solução para painel causal.

## Clarificação inicial (quando necessária)

Se faltar contexto essencial, pergunte apenas o necessário:

- Qual é o nível de atribuição do tratamento e quantos clusters tratados/controle existem?
- Há serial correlation, shocks comuns, spillovers espaciais ou poucos clusters?
- O desenho é DiD, event study, staggered DiD, SDiD, SCM, factor model, dose contínua ou N=1 tratado?
- O objetivo inferencial é p-valor, intervalo, teste de pre-trends, equivalence test, sensibilidade ou decisão substantiva?
- O paper precisa responder a parecerista, justificar robustez ou escolher uma inferência principal?

Se os arquivos já respondem, declare as inferências e prossiga.

## Workflow

1. Identifique a fonte de variação usada para identificar o efeito e o número efetivo de unidades independentes.
2. Defina o nível correto de cluster: normalmente o nível de atribuição/exposição do tratamento, com atenção a serial correlation e agregação.
3. Avalie se há poucos clusters, poucos tratados, clusters desbalanceados ou tratamento concentrado. Se houver, erro-padrão cluster convencional pode falhar.
4. Verifique se os intervalos e p-valores acompanham a agregação do estimador: ATT(g,t), efeito dinâmico, média agregada, unidade sintética, dose-resposta.
5. Separe inferência para efeito principal, pre-trends, placebos, múltiplos testes e análise de equivalência.
6. Recomende a inferência principal e as inferências complementares necessárias.

## Escolhas práticas

- **DiD com painel e muitos clusters**: cluster no nível de atribuição; considere two-way clustering quando houver choques correlacionados por unidade e tempo não capturados adequadamente.
- **Poucos clusters ou poucos tratados**: use wild cluster bootstrap, CR2/clubSandwich, randomization inference, permutation/placebo, ou métodos específicos para few treated units.
- **Event study**: reporte bandas simultâneas ou ajuste para múltiplos leads/lags quando a interpretação depende do padrão dinâmico; não use apenas testes lead-a-lead.
- **SCM/SDiD com uma ou poucas unidades tratadas**: use placebo-in-space/time, permutation inference, leave-one-out, conformal/sensitivity intervals quando apropriado; seja explícito sobre poder limitado.
- **Factor models/matrix completion**: verifique incerteza por bootstrap adequado à dependência, validação placebo, e sensibilidade à seleção de fatores/tuning.
- **Spatial spillovers**: considere Conley/spatial HAC ou redesenho do estimando se a interferência invalida SUTVA.
- **Equivalence tests**: use para mostrar que pre-trends ou efeitos residuais são pequenos em escala substantiva; não transforme não significância em evidência de equivalência.
- **Bayesiano**: útil para partial pooling, poucos tratados e integração de incerteza, mas deve explicitar priors, posterior predictive checks e sensibilidade; não substitui identificação.

## Sinais de alerta

- Erros-padrão robustos HC em painel com serial correlation.
- Cluster abaixo do nível de tratamento.
- P-valores convencionais com um ou poucos tratados.
- Placebos tratados como prova binária de validade.
- Pre-trends avaliados por não significância sem poder ou equivalence threshold.
- Muitas especificações e outcomes sem controle de multiplicidade ou clareza de análise confirmatória.

## Output

Produza um parecer em Markdown:

```markdown
# Parecer de inferência causal

## Estrutura de dependência e clusters
## Inferência principal recomendada
## Problemas com erros-padrão/p-valores atuais
## Placebos, pre-trends e equivalence tests
## Robustez, sensibilidade e alternativa bayesiana
## Veredito
[Adequada / adequada com ajustes / frágil / inferência não confiável]
```

Para localizar literatura por questão metodológica, consulte [as referências](references/method-library.md).
