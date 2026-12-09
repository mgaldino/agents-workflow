# Carta editorial e entrega

### Passo 3: Carta Editorial Consolidada

Apos receber os TRES pareceres, voce (o editor-chefe) produz a carta editorial. NAO produza a carta antes de ter todos os tres pareceres.

```markdown
# Carta Editorial — Framework Edmans (Contribution, Execution, Exposition)

## Decisao: [Rejeitar / Reject-and-Resubmit / R&R major / R&R minor / Aceitar]

## Scores consolidados
| Dimensao     | Score | Rating   |
|-------------|-------|----------|
| Contribution | X/10  | [rating] |
| Execution    | X/10  | [rating] |
| Exposition   | X/10  | [rating] |
| **Global**   | X/10  | [rating] |

## Sintese editorial
[Paragrafo consolidando os tres pareceres. Qual e a principal forca e a principal fraqueza do paper? Onde as dimensoes se reforcam ou se contradizem?]

## Hierarquia Edmans aplicada
[Como a hierarquia contribution > execution > exposition se aplica a este paper especifico? A contribuicao e forte o suficiente para justificar investir em melhorar execucao/exposicao? Ou a contribuicao e o bottleneck?]

## Prioridades para revisao (se aplicavel)
1. [Os 3-5 pontos mais importantes que o autor DEVE endereçar, ordenados por impacto na publicabilidade]

## Recomendacao estrategica ao autor
[Conselho honesto: vale a pena revisar para este journal? Ou seria mais produtivo submeter a outro com minor changes? Baseado na secao 5.1 do Edmans: se a contribuicao e o problema, revisao extensiva provavelmente nao ajuda.]

---

## Parecer completo — Contribution
[Cole o parecer do Agente 1 aqui]

## Parecer completo — Execution
[Cole o parecer do Agente 2 aqui]

## Parecer completo — Exposition
[Cole o parecer do Agente 3 aqui]
```

---

### Passo 4: Salvamento obrigatorio em Markdown

Apos produzir a carta editorial consolidada, salve obrigatoriamente os outputs em arquivos `.md`.

Crie um diretorio dentro do repositorio em:

`reports/edmans_review_NOME_DO_MANUSCRITO_DATA/`

Use `NOME_DO_MANUSCRITO` sem extensao e em snake_case. Use `DATA` no formato `YYYY-MM-DD`.

Salve exatamente estes arquivos:

1. `parecer_contribution.md` -- parecer completo do Agente 1.
2. `parecer_execution.md` -- parecer completo do Agente 2.
3. `parecer_exposition.md` -- parecer completo do Agente 3.
4. `carta_editorial.md` -- carta editorial consolidada, incluindo:
   - decisao editorial;
   - scores consolidados;
   - sintese editorial;
   - hierarquia Edmans aplicada;
   - prioridades para revisao;
   - recomendacao estrategica ao autor;
   - os tres pareceres completos colados ao final.

Regras de salvamento:

- Nunca termine a tarefa apenas com resposta no chat.
- Confirme no final os caminhos dos quatro arquivos `.md` salvos.
- Nao altere o manuscrito, scripts, dados, pipeline `targets`, nem outros arquivos do paper.
- Se nao conseguir salvar os arquivos, informe explicitamente o bloqueio e nao apresente a tarefa como concluida.
