---
name: adjudicate-review
description: Verify incoming referee, agent, audit, or code-review findings against the exact source and any current argument contract before fixes are authorized. Use after substantive or multi-agent review; every finding remains a candidate until classified as CONFIRMED, PARTIAL, REFUTED, or UNRESOLVED.
---

# Adjudicate Review

Converta comentários de revisão em decisões verificadas. Fluência, especificidade, número de linha e concordância entre revisores não transformam um finding em fato.

Esta skill é uma camada de revisão. Ela não edita o artefato e não implementa correções. Um implementador separado só recebe findings adjudicados e autorizados.

## Entradas

- artefato exato revisado;
- um ou mais pareceres ou listas de findings;
- contrato produzido por `argument-fidelity-gate`, quando o fluxo o exigir;
- outputs, código ou referências necessários para verificações mecânicas.

Salve os resultados, por padrão, em:

```text
quality_reports/adjudication/<slug>/<sha-curto>/adjudication_roundN.md
quality_reports/adjudication/<slug>/<sha-curto>/adjudication_roundN.json
```

## 1. Verifique a identidade do artefato

Antes de avaliar findings:

1. recalcule o SHA-256 do artefato;
2. confirme que o revisor viu a versão pretendida, sem truncamento ou conversão defeituosa;
3. quando houver contrato, confirme `PASS`, `contract_id` e igualdade entre o hash do contrato e o artefato atual;
4. se o contrato estiver incorreto ou obsoleto, marque a adjudicação `BLOCKED` e revalide-o pelo [procedimento compartilhado](../argument-fidelity-gate/references/revalidation.md). Preserve o contrato anterior e não o corrija silenciosamente durante a adjudicação.

Problemas de paginação, referências ausentes ou seções “faltantes” podem ser falhas do artefato enviado, não do conteúdo.

## 2. Normalize os findings sem alterar seu sentido

Atribua ID estável a cada finding e preserve o texto original. Separe findings compostos quando partes diferentes puderem receber veredictos diferentes. Registre:

- fonte do parecer;
- tipo: `false_statement`, `logic_or_proof`, `overclaim`, `scope_or_consistency`, `method`, `exposition`, `artifact`;
- severidade proposta;
- dimensão científica pertinente, sem substituições: reproducibilidade, fidelidade de implementação, mensuração, identificação, inferência, mecanismo e escopo são perguntas diferentes;
- decisões já tomadas pelo autor, marcadas como `held_decision`.

## 3. Verifique cada finding

Abra a localização citada e procure também o contexto governante: pressupostos anteriores, definições, notas, ambientes formais, captions, apêndices ou código consumidor.

Prefira verificações mecânicas quando houver resposta computável: executar uma identidade, resolver uma referência, procurar um símbolo, reproduzir uma tabela, testar um caso adversarial ou comparar bytes. Registre comando, output relevante e resultado; não trate a confiança do agente como evidência.

Compare o finding com o contrato, mas volte sempre ao artefato. O contrato é uma restrição anti-strawman, não autoridade superior ao texto. Se uma crítica contradiz o contrato:

- descarte-a apenas quando o artefato fornecer evidência que a refute;
- confirme-a quando trouxer contraprova textual válida;
- se a contraprova revelar erro material no contrato, bloqueie e reabra o gate.

## 4. Classifique

Use exatamente um status primário:

- `CONFIRMED`: o defeito descrito existe no escopo relevante;
- `PARTIAL`: existe um problema, mas não com toda a extensão, causa ou solução alegada;
- `REFUTED`: o artefato contém evidência que invalida o finding;
- `UNRESOLVED`: a evidência disponível não permite decisão segura.

Cada status exige localizador e raciocínio. `CONFIRMED` exige `defect_evidence`; `REFUTED` exige `refuting_evidence`; `PARTIAL` exige ambos. Finding sem localização verificável não pode ser `CONFIRMED` apenas por plausibilidade.

Avalie separadamente a correção proposta. Um diagnóstico correto pode vir acompanhado de solução que muda estimando, escopo, equilíbrio, claim ou requisito do cliente. Marque a proposta como `safe`, `unsafe`, `owner_decision`, `not_provided` ou `needs_design`.

## 5. Produza o record

Use [references/finding-schema.md](references/finding-schema.md) para os arquivos JSON e Markdown. O relatório deve apresentar:

- findings confirmados e parciais, com evidência;
- findings refutados e a passagem que os refuta;
- itens não resolvidos;
- decisões reservadas ao autor;
- correções propostas que seriam perigosas;
- contagens por status e veredicto da adjudicação.

Veredictos possíveis:

- `READY_FOR_IMPLEMENTATION`: há defeitos confirmados/parciais, o artefato e o contrato estão atuais e nenhum item material permanece não resolvido;
- `NO_CONFIRMED_DEFECTS`: não há defeito confirmado ou parcial e nada material permanece não resolvido;
- `BLOCKED`: hash/contrato inválido, artefato defeituoso ou finding material não resolvido impede encaminhamento seguro.

Valide o record:

Substitua `DIRETORIO_DA_SKILL` pelo caminho da pasta que contém este `SKILL.md` e os demais marcadores pelos caminhos dos arquivos da revisão.

```bash
python3 "DIRETORIO_DA_SKILL/scripts/validate_adjudication.py" "CAMINHO_DA_ADJUDICACAO_JSON" --artifact "CAMINHO_DO_ARTEFATO" --contract-file "CAMINHO_DO_CONTRATO_JSON"
```

Use `--contract-file` quando o registro exigir um contrato. O script verifica a estrutura do registro e os hashes do artefato e do contrato informado. A conferência dos pareceres e de seus apontamentos exige leitura das fontes.

## Encaminhamento

Passe ao implementador somente findings `CONFIRMED` e a parte confirmada dos `PARTIAL`, com IDs, localizadores e limites da intervenção. Não repasse patches inseguros nem decisões do autor como correções automáticas.

Um record global `BLOCKED` mantém visíveis todas as pendências. Ele não exige interromper trabalho demonstravelmente independente. Para encaminhar uma parte segura, preserve o record global integral e produza um record delimitado ao componente, com IDs originais, referência ao record global e evidência de que as correções não dependem dos itens bloqueados. Valide esse record no mesmo schema e contra o artefato e contrato atuais. Não omita dependências, findings desfavoráveis ou um contrato inválido para obter `READY_FOR_IMPLEMENTATION`. Se a independência não puder ser demonstrada, mantenha o encaminhamento bloqueado.

Depois da implementação, gere novo hash, reconstrua o artefato quando aplicável e faça verificação independente das alterações e dependências afetadas. Antes de nova crítica substantiva, revalide o contrato para a versão atual conforme o procedimento compartilhado; preserve a evidência anterior.

`READY_FOR_IMPLEMENTATION` é um veredicto técnico. A autorização para aplicar vem do pedido ou da conversa. Se ela já existe para as correções seguras e adjudicadas, encaminhe-as ao implementador sem nova pausa; decisões do autor continuam reservadas. Uma tarefa de adjudicação isolada termina com o record e o encaminhamento solicitado, sem editar o artefato.
