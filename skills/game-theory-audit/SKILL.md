---
name: game-theory-audit
description: Auditar provas e condições de equilíbrio em modelos de teoria dos jogos. Usar para verificar resultados existentes.
---

# Game Theory Audit — Verificacao de Provas Game-Teoricas

Audita a microfundacao game-teorica de papers academicos em ciencia politica, economia politica e RI. Identifica gaps entre o que o paper afirma e o que as condicoes standard requerem.

## Quando usar

- Apos escrever ou revisar um modelo formal com componente de teoria dos jogos
- Durante uma auditoria solicitada, quando o paper cita resultados canonicos (Morris-Shin, Milgrom-Shannon, etc.) sem verificar condicoes
- Para um stress-test solicitado de provas antes de submissão
- Para identificar o que pode ser formalizado em Lean 4

## Processo

### Fase 1: Identificacao do tipo de jogo

Ler o modelo do paper e classificar em uma das categorias:

| Tipo | Referencias canonicas | Condicoes-chave |
|------|----------------------|-----------------|
| **Global games / Coordenacao** | Morris-Shin (1998, 2003), Carlsson-van Damme (1993) | Dominance regions, prior difuso, MLRP, complementaridade estrategica |
| **Signaling** | Spence (1973), Cho-Kreps (1987) | Single-crossing, condicoes de Cho-Kreps para refinamento |
| **Bargaining** | Rubinstein (1982), Nash (1950) | Paciencia, outside options, informacao completa/incompleta |
| **Mechanism design** | Myerson (1981), Gibbard-Satterthwaite | Incentive compatibility, individual rationality, revelation principle |
| **Repeated games** | Fudenberg-Maskin (1986) | Folk theorem conditions, discount factor, observabilidade |
| **Bayesian persuasion** | Kamenica-Gentzkow (2011) | Concavificacao, commitment |

Identifique o tipo pelos jogadores, timing e informação no texto. Pergunte somente se faltar uma decisão que altere o conceito de solução ou o objeto da auditoria.

### Fase 2: Checklist de condicoes

Para cada tipo de jogo, verificar se o paper satisfaz as condicoes standard. Abaixo o checklist para o tipo mais comum em CP/RI (global games). Para outros tipos, adaptar usando as referencias canonicas.

#### Checklist: Global Games / Coordenacao

**Estrutura do jogo:**
- [ ] Fundamental continuo (omega em R, nao binario)
- [ ] Sinais privados s_i = omega + sigma * epsilon_i com epsilon iid
- [ ] Distribuicao F com MLRP, suporte pleno, simetria
- [ ] Prior sobre omega especificado (uniforme improprio = mais limpo)
- [ ] Acoes binarias (participar/abster)
- [ ] Payoff de participacao depende de crenca q_i sobre acao agregada

**Condicoes de unicidade (Morris-Shin Theorem 2.2):**
- [ ] Dominance regions existem: omega alto -> participar dominante; omega baixo -> abster dominante
- [ ] Complementaridade estrategica: payoff de participar crescente na participacao dos outros
- [ ] Single-crossing: best responses sao estrategias de threshold
- [ ] Contraction: mapeamento de melhor-resposta e contracao (segue das condicoes acima + M-S)

**Estatica comparativa (pi* em sigma):**
- [ ] Unicidade estabelecida primeiro (pre-requisito)
- [ ] Mecanismo correto: Laplacian property (prior uniforme) ou diferenciacao implicita com sinais corretos
- [ ] NAO usar argumento Blackwell para jogo (vale para decisao individual, nao para feedback estrategico)
- [ ] Restricao de parametros para limite low-noise: pi_bar < b/(b+m) para risk dominance
- [ ] Limites: sigma->0 da pi* alto, sigma->inf da pi* baixo
- [ ] Monotonicidade estrita (nao fraca) se quiser threshold unico

**Formalizavel em Lean:**
- [ ] Payoff algebra: dominance em q=0 e q=1, q* em (0,1), payoff monotono em q
- [ ] Single-crossing: participar iff q >= q*
- [ ] Conexao kappa_bar, phi_bar com condicoes de estabilidade
- [ ] NÃO formalizavel sem infraestrutura nova: contraction mapping, integrais sobre distribuicoes

### Fase 3: Agente adversarial

Lancar um agente com o seguinte prompt template (adaptar ao paper especifico):

```
You are a [type of expert] reviewing a [type of paper] that claims to use [canonical framework] to microfound [mechanism]. Your job is to find problems. Be adversarial.

[Insert paper context: model setup, key claims, proof sketches]

For each step of the proof:
1. Is the step logically correct?
2. What additional conditions are needed?
3. Could it fail for this specific game?

Output: structured report with verdict, critical issues, minor issues, recommendations.
```

O agente deve:
- Ser especifico sobre o tipo de expert ("mathematical game theorist with expertise in global games")
- Receber contexto completo (definicoes, payoffs, signal structure, provas)
- Ter checklist especifica ao tipo de jogo
- Produzir report salvo em `quality_reports/`

### Fase 4: Sugestoes de formalizacao em Lean

Com base no checklist e no report adversarial, classificar cada componente:

| Componente | Formalizavel? | Dificuldade | Ferramenta |
|------------|--------------|-------------|------------|
| Algebra de payoffs (dominance, thresholds) | Sim | Facil | linarith, nlinarith, field_simp |
| Condicoes de estabilidade (P1-P7 style) | Sim | Facil-Medio | Prop files existentes |
| Comparative statics algebricos | Sim | Medio | nlinarith com hints |
| Unicidade via contraction | Nao (sem infra) | Muito dificil | Requer global games em Mathlib |
| Integrais sobre distribuicoes | Nao (sem infra) | Muito dificil | Requer MeasureTheory avancado |

Recomendar ao usuario o que formalizar e o que deixar como citacao.

### Fase 5: Report final

Produzir report em `quality_reports/YYYY-MM-DD_game-theory-audit.md` com:

```markdown
# Game Theory Audit — [Paper Title]

**Date**: YYYY-MM-DD
**Game type**: [tipo identificado]
**Canonical reference**: [referencia principal]

## Checklist de condicoes
[checklist preenchido com status e notas]

## Issues identificados
### Criticos (podem invalidar resultados)
### Medios (requerem atencao)
### Menores (defensiveis mas devem ser reconhecidos)

## Sugestoes de formalizacao em Lean
[tabela com componentes, dificuldade, status]

## Recomendacoes de edicao
[lista de edições sugeridas no paper, com localizacao]
```

## Exemplo de uso

```
/game-theory-audit
```

Sem argumentos: analisa o paper no diretorio corrente, identifica o tipo de jogo, e executa o processo completo.

```
/game-theory-audit Lemma 2
```

Com argumento: foca no resultado especificado.

## Licoes aprendidas (desta sessao)

1. **omega binario vs continuo**: Global games requer fundamental continuo. Se o paper usa perda binaria (l_t in {0,L}), separar omega (continuo, fundamental do jogo) de l_t (binario, payoff-relevant). Letras diferentes para variaveis diferentes.

2. **Blackwell nao vale para jogos**: Blackwell degradation e argumento decision-teorico. Em jogos com feedback estrategico, sigma entra por multiplos canais. Usar Laplacian property (Morris-Shin) em vez de Blackwell para estatica comparativa.

3. **Unicidade requer verificacao explicita**: Nao basta citar "Morris-Shin Theorem 2.2". Verificar: dominance regions (algebra, formalizavel em Lean), prior (especificar), MLRP (assumption), complementaridade (estrutura do jogo).

4. **Restricao pi_bar < b/(b+m)**: Necessaria para risk dominance selecionar participacao no limite low-noise. Knife-edge se pi_bar = b/(b+m). Deve ser assumption explicita.

5. **Laplacian property simplifica tudo**: Com prior uniforme improprio, cutoff de equilibrio em omega-space e independente de sigma. Estatica comparativa vem por diferenciacao direta de F((omega* - omega_0)/sigma).
