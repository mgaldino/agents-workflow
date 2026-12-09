---
name: rastrear-regra
description: Quando o usuário ou o próprio agente perceber que um comportamento já corrigido se repetiu (“já pedi isso”, “de novo”), rastrear a instrução que pode explicá-lo e propor a menor edição na origem.
---

# Rastrear uma regra após uma correção repetida

Identifique o que o agente voltou a fazer, qual foi a correção anterior e a que situação ela se aplicava. O relato do usuário basta para iniciar a busca. Uma primeira correção ou uma preferência nova segue o fluxo normal, salvo pedido explícito de rastreamento.

Procure as palavras do episódio nas instruções aplicáveis à tarefa, como `AGENTS.md`, `CLAUDE.md`, a skill usada, a memória do projeto ou o plano vigente. Comece pela fonte mais provável. Confira o trecho no arquivo e confronte-o com a fala ou decisão original. Considere qual assistente, projeto, etapa ou arquivo a regra alcança e se ela já existia na data do episódio. Uma cópia arquivada ou uma regra de outro projeto, sozinha, não explica a reincidência.

- Se encontrar uma orientação que justificaria o comportamento, cite o arquivo, a linha e as palavras relevantes. Distinga a exigência escrita da sua interpretação. Só afirme que o agente seguiu aquele trecho se o registro do episódio mostrar isso. Sem esse registro, apresente o trecho como explicação possível. Se a memória ampliou uma exceção local, procure a qualificação que se perdeu.
- Mostre o **antes e o depois** da menor edição no arquivo que mantém a orientação. Pode bastar cortar uma frase, restringir sua aplicação ou apontar para uma decisão vigente. Use dois casos próximos para conferir a fronteira da mudança. Diga como o agente agiria no caso coberto pela correção e no caso em que a regra anterior continua válida.
- Se a orientação vigente já era clara, reconheça o erro de aplicação. Se faltar evidência, indique onde procurou e o que ficou indeterminado. Em ambos os casos, encerre o diagnóstico sem inventar uma causa ou propor uma nova regra.

Entregue a proposta em poucas linhas. Só altere instruções ou memórias se houver autorização explícita para essa alteração. Quando o pedido em curso já autorizar corrigir o trabalho afetado, faça a correção sem esperar uma decisão sobre a proposta.
