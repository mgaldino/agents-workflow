# Revalidação de contrato após mudanças

Use quando existir um contrato anterior e o artefato ou uma fonte relevante tiver mudado. O objetivo é vincular uma interpretação novamente verificada à versão atual. Preserve o contrato e a evidência anteriores; nunca apenas troque o hash em um record aprovado.

## Decidir a extensão da revisão

1. Identifique contrato/artefato anterior, versão atual e fontes editáveis, com SHA-256. Valide a integridade da base anterior quando disponível. Um hash isolado sem acesso ao conteúdo anterior não permite estabelecer um diff seguro.
2. Compare os conteúdos e os outputs afetados. Inclua tabelas, captions, fórmulas, notas e apêndices. Para PDF/DOCX gerado, distinga mudanças de metadados, layout e conteúdo; a igualdade do texto extraído não exclui mudanças em imagens, símbolos ou tabelas.
3. Classifique o impacto com localizadores e evidência:
   - `editorial`: gramática, tipografia, layout ou metadados sem mudança de significado, números, fórmulas, definições, evidência ou escopo. Confira cada alteração e eventuais deslocamentos de referências; reutilize a leitura das partes demonstravelmente intactas.
   - `substantive_scoped`: alteração em claims, premissas, resultados ou evidência com dependências identificáveis. Releia as seções afetadas e quem depende delas; use leitores independentes conforme o fluxo original e refaça a síntese das implicações globais.
   - `full`: argumento reorganizado, impacto distribuído/incerto, extração incomparável ou ausência de uma base confiável. Execute o gate completo.
4. Uma alteração pequena pode ser substantiva: sinal de desigualdade, denominador, hipótese, negação, unidade, horizonte ou condição de equilíbrio. Comprimento do diff não é critério suficiente.

## Produzir a versão atual

Crie novo diretório para o hash atual, novo `contract_id` e os records Markdown/JSON do schema vigente. Atualize hashes do artefato e de todas as fontes, metadados do documento e localizadores. Preserve os IDs de claims que mantiverem o significado; registre adições, mudanças e exclusões.

Salve `revalidation.md` no novo diretório com:
- contrato anterior, ID e hashes; artefato atual e hashes;
- classificação de impacto, diff/caminhos e evidência que a sustenta;
- seções e dependências reexaminadas, com responsável e resultado;
- leituras reaproveitadas, seus caminhos/hashes e justificativa de integridade;
- localizadores atualizados e checagem de coerência global;
- ambiguidades e status de cada check do gate.

O novo mapa deve cobrir todas as seções substantivas. Ao reaproveitar um `section_read`, registre sua origem e a verificação atual; não atribua uma nova leitura a um agente que não a realizou. Ao mudar a paginação ou a numeração, atualize os localizadores consumidos pelos revisores.

Referencie `revalidation.md` em `gate.reasons` e na renderização Markdown. Preencha os campos do schema `1.0` e execute [o validador](../scripts/validate_contract.py) com o artefato atual, conforme o comando no [`SKILL.md`](../SKILL.md). A decisão de manter `PASS` exige verificar as condições substantivas do gate, além da estrutura dos arquivos e do hash do artefato.

Uma dúvida material impede o `PASS` atual; corrija ou amplie a revisão. Prossiga sem nova permissão nas verificações já autorizadas. Encaminhe ao autor somente decisões substantivas que o pedido ainda não resolveu.
