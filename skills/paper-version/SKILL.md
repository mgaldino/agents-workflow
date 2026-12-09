---
name: paper-version
description: Versionar manuscritos com Git e tags quando o usuário solicitar uma versão ou um snapshot, preservando os arquivos canônicos e mudanças em andamento.
---

# Versionar um manuscrito

## Identificar o alvo

Consulte as instruções e o arquivo de estado do projeto para identificar o manuscrito ativo, o apêndice e as fontes que compõem a versão. Confira `git status --short`, `git diff --cached --name-only` e as tags existentes. Use a convenção de nomes do projeto e confirme somente as escolhas que o pedido deixou em aberto.

Quando o pedido for uma cópia avulsa, prepare a cópia solicitada. Uma migração de versões em arquivos para tags, com renomeação de fontes, depende do escopo autorizado. Preserve cópias de submissão e outros artefatos históricos.

## Registrar um snapshot

1. Identifique o commit que deve receber a tag. Se o snapshot corresponde a um commit existente, use o SHA desse commit.
2. Se for necessário registrar conteúdo atual, confira o diff dos caminhos autorizados. Para um arquivo novo, adicione apenas esse caminho. Crie o commit limitando-o aos arquivos do snapshot, inclusive quando houver mudanças já preparadas em outros arquivos.
3. Confira o commit e a tag antes de avançar. Crie a tag anotada e confira a referência resultante.

Exemplo com um manuscrito rastreado e uma tag que segue a convenção do projeto:

```bash
git diff HEAD -- "manuscrito.Rmd"
git commit --only -m "Registra a versão 2 do manuscrito" -- "manuscrito.Rmd"
git show --stat HEAD
git tag -a v2.0 HEAD -m "Versão 2 do manuscrito"
git rev-parse 'v2.0^{commit}'
git show 'v2.0:manuscrito.Rmd'
```

Inclua todos os caminhos que compõem essa versão no comando de commit, quando aplicável. Uma tag aponta para o conteúdo já registrado no Git. Identifique à parte qualquer mudança local pendente necessária para reproduzir a versão. Preserve alterações alheias e evite operações globais no índice ou na árvore de trabalho.

Para consultar uma versão anterior à renomeação do manuscrito, use em `git show` o caminho registrado naquela tag. Para comparar duas versões que usavam nomes diferentes, examine o diff entre as tags, incluindo os caminhos antigo e novo.

## Entregar

Informe o commit, a tag, os caminhos incluídos e o estado das mudanças pendentes relevantes. Atualize a nota de estado do projeto quando a versão exigir registro. A publicação de um commit ou tag no remoto requer a autorização correspondente.
