---
name: causal-did-estimation
description: Revisar escolhas de estimadores e código em DiD e painéis causais, conforme estimando, desenho e heterogeneidade.
---

# Causal DiD Estimation

Avalie se a estratégia de estimação implementa o estimando causal pretendido. Trate especificação, controles, transformações, amostra e código como decisões substantivas, não como detalhes técnicos.

## Clarificação inicial (quando necessária)

Se faltar contexto essencial, pergunte apenas o necessário:

- Qual é o estimando alvo: ATT, ATT(g,t), efeito dinâmico, efeito médio agregado, efeito de dose, efeito para uma unidade tratada?
- O tratamento é escalonado, simultâneo, reversível, contínuo ou único?
- Quais controles, efeitos fixos, transformações e exclusões foram usados?
- Há scripts R, tabelas, logs ou outputs que precisam ser auditados?
- O objetivo é escolher método, revisar implementação, ou responder a crítica metodológica?

Se os arquivos já contêm essas respostas, declare as inferências e prossiga.

## Workflow

1. Reconstrua estimando, método e amostra analítica a partir do texto/código.
2. Verifique alinhamento entre pergunta causal e estimador. O método deve estimar o contraste descrito no paper.
3. Audite o desenho da amostra: unidades excluídas, janelas temporais, balanceamento de painel, missingness, trimming, donor pool, cohorts tratados, never-treated e not-yet-treated.
4. Audite controles: use apenas covariáveis pré-tratamento ou claramente exógenas ao tratamento. Marque mediadores, colliders, denominadores pós-tratamento e heterogeneidade contemporânea como risco de post-treatment bias.
5. Audite transformações: logs, IHS, taxas, deflatores, winsorization, padronização, agregação temporal, denominadores e reversões de escala devem preservar interpretação causal.
6. Audite implementação em R: pacotes, fórmula, fixed effects, pesos, clustering declarado, seeds, caminhos, outputs e reprodutibilidade. Ao selecionar colunas em R, preserve o padrão `dplyr::select()`.
7. Recomende reestimações mínimas: não proponha uma bateria enorme se duas ou três especificações resolvem o problema central.

## Escolha de estimador

- **TWFE simples**: aceitável sobretudo em 2x2 ou efeitos homogêneos plausíveis. Em adoção escalonada, trate como baseline descritivo salvo justificativa forte.
- **Event study dinâmico**: verifique baseline, cohorts, leads/lags, bins, janelas vazias, unidades sempre tratadas e comparação entre not-yet-treated/never-treated.
- **Heterogeneity-robust DiD**: prefira estimadores que explicitam ATT(g,t), agregação e grupo de comparação quando há adoção escalonada ou efeitos heterogêneos.
- **SDiD/SCM/Augmented SCM**: verifique construção de pesos, restrições de donor pool, predictors, regularização, ajuste de covariáveis, placebo e sensibilidade a unidades influentes.
- **Factor models/matrix completion**: verifique seleção de fatores/tuning, validação fora da amostra, pré-período suficiente, extrapolação e sensibilidade a regularização.
- **Tratamento contínuo**: verifique estimando de dose, suporte comum por intensidade e interpretação marginal/agregada.

## Bad controls e exclusões

Marque como problema grave:

- Controles medidos depois do tratamento que podem ser mecanismo, collider ou outcome intermediário.
- Fixed effects contemporâneos definidos por consequência do tratamento.
- Excluir observações afetadas pelo tratamento para melhorar fit.
- Redefinir amostra ou outcome com informação pós-tratamento sem justificar o estimando resultante.
- Usar covariáveis que são "pré" para algumas cohorts e "pós" para outras.

## Output

Produza um parecer em Markdown:

```markdown
# Parecer de estimação causal

## Estimando e especificação reconstruídos
## Alinhamento método-estimando
## Controles, fixed effects e bad controls
## Transformações e amostra analítica
## Implementação e reprodutibilidade
## Reestimações recomendadas
## Veredito
[Correta / adequada com ajustes / frágil / estimador não responde à pergunta]
```

Para localizar literatura por questão metodológica, consulte [as referências](references/method-library.md).
