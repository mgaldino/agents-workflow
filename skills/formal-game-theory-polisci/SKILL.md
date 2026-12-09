---
name: formal-game-theory-polisci
description: Construir ou refinar modelos estratégicos para ciência política e RI, definindo jogadores, timing, informação e payoffs.
---

# Formal Game Theory for Political Science

## Overview

Aplicar teoria dos jogos com rigor formal e foco substantivo em ciência política. Produzir modelos defensáveis, com premissas explícitas, solução consistente e previsões testáveis.

## Operating Rules

1. Perguntar sobre escopo apenas quando faltar informação que mude materialmente o modelo; caso contrário, prosseguir com premissas explícitas.
2. Fazer follow-up apenas quando houver bloqueio real ou risco de modelar o problema errado.
3. Declarar explicitamente hipóteses comportamentais e institucionais.
4. Separar primitivos do modelo (inputs) de resultados de equilíbrio (outputs).
5. Não aceitar conclusão sem demonstrar racionalidade estratégica e consistência informacional.
6. Se houver mais de um equilíbrio, explicar seleção de equilíbrio e implicações.
7. Se o usuário quiser ponte empírica, explicitar hipóteses observáveis e requisitos de dados sem depender de simulação.
8. Registrar limitações e alternativas plausíveis de modelagem.

## Workflow

### Step 0: Clarificação de Escopo (quando necessária)

Se faltarem informações essenciais, perguntar somente o mínimo necessário:
1. Qual é o puzzle substantivo em uma frase?
2. Quem são os atores estratégicos e quais objetivos cada um maximiza?
3. A interação é simultânea ou sequencial?
4. A informação é completa, incompleta, perfeita ou imperfeita?
5. Qual instituição ou regra do jogo estrutura os incentivos?
6. Quais variáveis exógenas importam?

### Step 0b: Follow-up (somente se necessário)

Se necessário para evitar erro de modelagem, perguntar:
1. Há restrições de compromisso crível, enforcement ou reputação?
2. Existem tipos privados?
3. Qual é o horizonte temporal?
4. O objetivo é explicação teórica, previsão, desenho institucional ou teste empírico?
5. O foco deve ser derivação formal, interpretação substantiva, ou ambos?

Se faltar resposta, prosseguir com premissas explícitas e rotuladas.

### Step 1: Escolher a Forma do Jogo

Usar esta regra:
- Forma normal: interação simultânea ou quando timing não for central.
- Forma extensiva: interação sequencial, ameaça, sinalização, barganha dinâmica.
- Repetido: quando reputação, punição ou cooperação intertemporal forem centrais.
- Bayesiano: quando há tipos privados e crenças importam para a estratégia.

### Step 2: Especificar Primitivos do Modelo

Definir em notação:
- Jogadores: `N = {1, ..., n}`
- Estratégias: `S_i` para cada jogador `i`
- Perfis estratégicos: `s = (s_1, ..., s_n)`
- Tipos (se houver): `T_i`
- Crenças (se houver): `mu_i`
- Payoffs: `u_i(s, t; theta)`
- Timing, nós de decisão, conjuntos de informação e chance move.

Escrever também uma versão em linguagem substantiva (quem move, o que observa, custo/benefício de cada ação).

### Step 3: Selecionar Conceito de Solução

- Nash equilibrium: jogos estáticos.
- Subgame Perfect Nash Equilibrium (SPNE): jogos dinâmicos com informação completa.
- Perfect Bayesian Equilibrium (PBE): jogos dinâmicos com informação incompleta.
- Estratégia mista: quando não há equilíbrio puro relevante.
- Equilíbrio em jogos repetidos: quando a disciplina estratégica depende do futuro.

Justificar por que o conceito escolhido é adequado ao mecanismo político analisado.

### Step 4: Resolver o Modelo

Proceder na ordem:
1. Derivar melhores respostas (ou indução retroativa).
2. Resolver condições de indiferença (se estratégia mista).
3. Verificar racionalidade sequencial (se dinâmico).
4. Atualizar crenças via Bayes quando aplicável (fora do caminho de equilíbrio, declarar regra).
5. Checar existência/multiplicidade de equilíbrios.
6. Identificar condições paramétricas para cada equilíbrio.

### Step 5: Estática Comparativa e Mecanismo Causal

Fazer perguntas:
1. Como o equilíbrio muda quando `theta` aumenta/diminui?
2. Qual mecanismo causal conecta parâmetro -> estratégia -> resultado?
3. Qual limiar crítico (threshold) muda comportamento estratégico?

### Step 6: Implicações Observáveis e Ponte Empírica

Traduzir o modelo em:
- Hipóteses falsificáveis (`H1`, `H2`, ...).
- Padrões observáveis esperados nos dados.
- Variáveis-proxy e potenciais ameaças de identificação.

Quando houver validação de dados, checar regras lógicas de datas e valores incompatíveis com a variável esperada.

### Step 7: Testes de Robustez do Modelo

Executar ao menos três robustezes:
1. Alterar ordem de movimentos.
2. Relaxar hipótese de informação.
3. Alterar forma funcional dos payoffs.

Informar o que permanece e o que muda.

## Quality Checklist

Antes de encerrar, validar:
1. Os jogadores têm objetivos claros e não contraditórios?
2. As estratégias são exaustivas e mutuamente exclusivas?
3. O timing está formalmente definido?
4. A estrutura informacional está consistente com o conceito de solução?
5. A solução apresentada satisfaz as condições formais de equilíbrio?
6. Há interpretação substantiva não tautológica?
7. As previsões são observáveis e potencialmente refutáveis?
8. Limitações e escopo externo estão explicitados?

## Output Template

```markdown
# Modelo Formal de Teoria dos Jogos: [Tema]

## 1. Puzzle e Motivação
[Problema substantivo e relevância em ciência política]

## 2. Ambiente Institucional
[Regras do jogo político e contexto]

## 3. Jogadores, Estratégias e Informação
- Jogadores:
- Estratégias:
- Timing:
- Informação:
- Parâmetros exógenos:

## 4. Formulação Formal
[Notação completa: N, S_i, T_i, mu_i, u_i]

## 5. Conceito de Solução
[Nash/SPNE/PBE + justificativa]

## 6. Solução do Jogo
[Derivação passo a passo]

## 7. Estática Comparativa
[Como parâmetros mudam equilíbrio]

## 8. Implicações Substantivas
[Interpretação política dos resultados]

## 9. Hipóteses Observáveis
- H1:
- H2:
- H3:

## 10. Robustez e Limitações
[Hipóteses críticas e alternativas]

## 11. Próximos Passos
[Extensões teóricas, ponte empírica e validações]
```

## Referências Canônicas (fontes e data de acesso)

- Stanford Encyclopedia of Philosophy. *Game Theory* (entrada atualizada em 2023). Acesso em 14-02-2026. [https://plato.stanford.edu/entries/game-theory/](https://plato.stanford.edu/entries/game-theory/)
- MIT OpenCourseWare. *17.810 Game Theory* (Spring 2021, Political Science). Acesso em 14-02-2026. [https://ocw.mit.edu/courses/17-810-game-theory-spring-2021/](https://ocw.mit.edu/courses/17-810-game-theory-spring-2021/)
- MIT OpenCourseWare. *17.881 Political Game Theory and Formal Models* (Fall 2004). Acesso em 14-02-2026. [https://ocw.mit.edu/courses/17-881-political-game-theory-and-formal-models-fall-2004/](https://ocw.mit.edu/courses/17-881-political-game-theory-and-formal-models-fall-2004/)
- Cambridge University Press. Morton, R. B. *Methods and Models* (Chapter 1: Scientific Process and Model Building). Acesso em 14-02-2026. [https://www.cambridge.org/core/books/methods-and-models/chapter-1-scientific-process-and-model-building/4D07FEE2B25B743A2406608A5184A287](https://www.cambridge.org/core/books/methods-and-models/chapter-1-scientific-process-and-model-building/4D07FEE2B25B743A2406608A5184A287)
- Nash, J. F. (1950). *Equilibrium Points in n-Person Games*. PNAS. Acesso em 14-02-2026. [https://pmc.ncbi.nlm.nih.gov/articles/PMC1063129/](https://pmc.ncbi.nlm.nih.gov/articles/PMC1063129/)
