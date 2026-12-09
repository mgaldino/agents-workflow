---
name: argument-fidelity-gate
description: Build and pass a source-bound argument contract before multi-reader, adversarial, or transformative review of a long or argumentally complex manuscript or analytical report. Use to prevent reviewers from criticizing a shared misreading; do not use for code-only review or purely mechanical proofreading.
---

# Argument Fidelity Gate

Estabeleça o que o documento realmente afirma antes de criticá-lo, reestruturá-lo ou reescrevê-lo. O produto é um contrato interpretativo ancorado no artefato exato, não uma avaliação de qualidade.

## Invariantes

- Leitores de seção e agente macro somente leem e registram. Não editam o documento.
- Não inferir um template empírico onde ele não se aplica. Campos inaplicáveis recebem justificativa explícita.
- Uma afirmação só entra no contrato com localização verificável no documento.
- Limitação reconhecida, ambiguidade textual e defeito substantivo são categorias distintas.
- O contrato está vinculado aos bytes revisados. Mudança do artefato invalida seu uso como `PASS` para a nova versão até revalidação documentada; preserve o record histórico.
- O contrato não torna o paper imune a críticas. Quem discordar dele deve apresentar contraprova localizada e provocar novo round do gate.

## Quando ativar

Ative obrigatoriamente antes de revisão com múltiplos leitores, Devil's Advocate ou reescrita substantiva quando houver qualquer um destes sinais:

- mais de aproximadamente 8.000 palavras;
- mais de 25 páginas renderizadas;
- mais de 6 seções substantivas;
- argumento distribuído entre teoria, design, resultados e apêndices;
- múltiplos estimandos, especificações, mecanismos ou condições de escopo;
- modelo formal cuja interpretação depende de proposições e pressupostos espalhados.

Também pode ser usado em textos mais curtos quando a complexidade, e não o tamanho, elevar o risco de strawman. Para proofread estritamente mecânico, compilação ou revisão apenas de código, não rode este gate.

## Preflight de integridade

1. Identifique o artefato exato que os leitores verão. Para PDF ou DOCX gerado, registre também a fonte editável quando disponível.
2. Calcule SHA-256 do artefato revisado e de cada fonte relevante. Não use cache de extração antigo como evidência atual.
3. Registre título, idioma, formato, palavras/páginas, seções substantivas e perfil do contrato: `general`, `empirical`, `formal` ou `consulting`.
4. Salve tudo em `quality_reports/argument_contracts/<slug>/<sha-curto>/`, salvo convenção explícita do projeto.

O diretório deve conter:

```text
section_map.md
section_reads/section_XX_<slug>.md
argument_contract.md
argument_contract.json
```

## Reutilização e revalidação

Se já existir contrato válido para os mesmos bytes e fontes pertinentes, confira identidade, cobertura do pedido e disponibilidade dos records e reutilize-o. Para artefato alterado, leia [references/revalidation.md](references/revalidation.md): revalide por impacto, preservando cobertura, localizadores e cadeia entre versões. Não repita todas as leituras por uma mudança editorial comprovada. Mudança de premissas, fórmulas, evidências ou escopo exige rever as partes afetadas e suas dependências; impacto incerto exige ampliar a leitura.

## 1. Mapa de seções

Leia o documento inteiro e crie `section_map.md` com título, localizador, função argumental, tabelas/figuras/proposições associadas e dependências entre seções. Divida unidades maiores que cerca de 4.000 palavras. Não trate referências ou apêndice puramente documental como seção substantiva, mas inclua apêndices que sustentem claims.

## 2. Leitura independente por seção

Use um leitor separado por seção substantiva, preferencialmente em paralelo e em contexto fresco. Cada leitor recebe o artefato completo para resolver referências, mas tem responsabilidade exclusiva por sua seção. Registre `reader_id` e preserve o relatório integral.

Prompt mínimo do leitor:

> Leia em detalhe a seção delimitada. Não critique o paper inteiro e não edite arquivos. Registre: tese da seção; claims explícitos; evidência; escopo e hedges; o que a seção explicitamente não afirma; ambiguidades reais; terminologia; e localizadores que sustentem cada item. Se não encontrar algo, escreva "não encontrei". Não extrapole.

Cada relatório deve conter:

- tese da seção;
- tabela `claim | localizador | evidência | scope/hedge`;
- não-afirmações;
- ambiguidades;
- termos que precisam permanecer consistentes;
- perguntas para o agente macro.

## 3. Síntese macro

Depois de concluídas as leituras, um agente macro lê o documento inteiro e todos os relatórios de seção. Ele produz `argument_contract.md` e `argument_contract.json` conforme [references/contract-schema.md](references/contract-schema.md).

O contrato universal inclui:

- tese, pergunta e contribuição;
- tipo e força dos claims;
- claims centrais ligados a evidência e escopo;
- condições de escopo e população/tempo relevantes;
- não-afirmações explícitas;
- terminologia autorizada;
- ambiguidades.

Preencha também o adaptador pertinente:

- `empirical`: tratamento/exposição, outcome, estimandos, especificação preferida e evidência de mecanismo;
- `formal`: jogadores, timing, informação, ações, equilíbrio, pressupostos, proposições, mecanismo e estática comparativa;
- `consulting`: mandato, tipo de avaliação, audiência, perguntas do cliente, achados, recomendações e escopo;
- `general`: use para contribuição metodológica, conceitual ou argumentativa que não caiba nos demais.

Não reduza a extração a abstract, introdução e conclusão. Essas partes informam o contrato, mas resultados, métodos, modelo, notas, tabelas e apêndices podem restringi-lo.

## 4. Loop de esclarecimento

Quando duas leituras divergirem ou o macro não conseguir localizar a base de uma interpretação, consulte novamente o leitor responsável. A pergunta deve contrapor interpretações concretas e exigir localizador, por exemplo: “a seção afirma X ou apenas Y?”.

Registre pergunta, resposta, evidência e resolução. Se a evidência não resolver a dúvida, mantenha-a como ambiguidade textual; não a converta em crítica substantiva.

## 5. Condição de passagem

Marque `PASS` somente quando:

- todas as seções substantivas tiverem cobertura;
- tese e claims centrais estiverem ancorados;
- identificação, mecanismo, inferência e escopo estiverem separados quando aplicáveis;
- a especificação preferida estiver correta ou explicitamente inaplicável;
- houver lista substantiva de não-afirmações;
- não restar ambiguidade interpretativa que altere uma crítica posterior;
- o hash do artefato continuar idêntico ao preflight.

Caso contrário, marque `FAIL`, corrija mapa ou síntese e execute novo round. Nunca faça o gate passar eliminando silenciosamente uma dúvida.

Valide o JSON:

Substitua `DIRETORIO_DA_SKILL` pelo caminho da pasta que contém este `SKILL.md` e os demais marcadores pelos caminhos dos arquivos da revisão.

```bash
python3 "DIRETORIO_DA_SKILL/scripts/validate_contract.py" "CAMINHO_DO_CONTRATO_JSON" --artifact "CAMINHO_DO_ARTEFATO"
```

## Uso downstream

Todo revisor posterior recebe o caminho do contrato, seu `contract_id` e o SHA-256. O contrato funciona como restrição anti-strawman:

- não atribuir ao documento claim ausente do contrato sem evidência textual nova;
- não apresentar limitação reconhecida como descoberta inédita;
- não ampliar um claim estreito para então refutá-lo;
- encaminhar findings incompatíveis com o contrato para `adjudicate-review`;
- se o artefato mudar, suspenda somente o uso do contrato obsoleto e execute a revalidação pertinente antes de nova crítica substantiva. Continue trabalho independente já autorizado.

O `PASS` registra fidelidade suficiente para a revisão no escopo verificado. A autorização para revisar ou editar vem do pedido e da conversa; não solicite nova aprovação apenas porque a revalidação terminou. O gate não certifica a validade científica do documento.
