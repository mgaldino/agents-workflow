---
name: edmans-review
description: Avaliar um paper nas dimensões Contribution, Execution e Exposition quando solicitado o framework Edmans.
---

# Revisão pelo framework Edmans


Avalie o paper em Contribution, Execution e Exposition conforme Alex Edmans (2025), “Learnings From 1,000 Rejections”, adaptado para Ciência Política. A hierarquia entre contribuição, execução e exposição é aproximada: use-a para explicar o julgamento, sem deixar apresentação compensar defeitos substantivos.

O entregável é uma revisão. Não altere manuscrito, análise, scripts, dados ou pipeline; salve os três pareceres e a carta editorial em Markdown.

## Preparar a leitura

Leia o manuscrito completo para entender pergunta, contribuição, estratégia empírica ou teórica e estrutura. Identifique o arquivo exato e o tipo de paper. Preserve o periódico e o escopo que o usuário tiver fornecido; a avaliação editorial é simulada.

Crie `reports/edmans_review_NOME_DO_MANUSCRITO_DATA/`, com nome sem extensão em snake_case e data `YYYY-MM-DD`. Preserve revisões anteriores com sufixo de execução quando o diretório já estiver ocupado.

## Delegar três pareceres

Use três subagentes independentes com contexto novo, um por dimensão. No Codex, use `collaboration.spawn_agent` com `task_name`, `message` e `fork_turns="none"`; em outro ambiente, use a ferramenta equivalente disponível. Execute em paralelo até a capacidade real ou em lotes. Não produza os três pareceres no contexto do coordenador.

| Leitor | Referência para o leitor | Arquivo de saída |
|---|---|---|
| Contribution | [Contribuição](references/contribution.md) | `parecer_contribution.md` |
| Execution | [Execução](references/execution.md) | `parecer_execution.md` |
| Exposition | [Exposição](references/exposition.md) | `parecer_exposition.md` |

Passe o caminho absoluto do manuscrito, a referência da dimensão, o escopo e o destino exclusivo do parecer. Cada leitor lê o paper completo e sua própria referência, salva o parecer integral e retorna caminho, score e síntese curta. As instruções de não editar se referem ao manuscrito e à análise; o arquivo do parecer é a saída autorizada.

Não envie conclusões de outros leitores ou o resultado desejado. O coordenador encaminha referências por dimensão em vez de carregar e copiar todos os prompts.

## Consolidar e concluir

Após receber os três pareceres completos, leia [o formato da carta e as regras de entrega](references/editorial-letter.md). Produza a síntese editorial, explicando como as dimensões interagem e quais revisões têm prioridade; preserve os pareceres integrais ao final da carta.

Salve `carta_editorial.md` junto dos três pareceres e confira que os quatro arquivos existem e contêm o resultado completo. Informe os caminhos e a recomendação principal. Se uma leitura ou escrita estiver bloqueada, declare cobertura incompleta e não apresente a revisão como concluída. O pedido de parecer não autoriza corrigir o paper ou submetê-lo.
