# Estrutura do relatório de cruzamento

Salve em `quality_reports/YYYY-MM-DD_literature-gap_cruzamento.md` do projeto. O relatório integral do leitor cego vai em arquivo separado (`YYYY-MM-DD_literature-gap_cego.md`) e não é reproduzido aqui. Use as seções abaixo, nesta ordem.

```markdown
# Gap a partir dos problemas da literatura: <título curto do paper>

**Data:** YYYY-MM-DD
**Manuscrito:** <caminho>
**Relatório do leitor cego:** <caminho>

## 1. Desenho desta rodada
- Pergunta entregue ao leitor cego (texto literal). Se havia mais de uma formulação, qual foi usada e quem escolheu.
- Lista de vizinhos, com a origem de cada um (manuscrito, parecer anterior, registros do projeto, escolha de um agente) e a versão do PDF lido.
- Modelo do leitor e consumo de tokens.

## 2. Conferência das citações
- Afirmações conferidas contra os PDFs, uma por linha, com o resultado.
- O que não foi conferido.
- Divergências de versão ou de rótulo nos arquivos.

## 3. Problemas em aberto segundo o leitor cego
Lista curta: cada problema, os vizinhos em que aparece e a página. Remeta ao relatório integral para as objeções por vizinho.

## 4. Cruzamento com a contribuição do manuscrito
Tabela: problema | classificação | linha do manuscrito | tinha pista na pergunta? (sim/não)

Classificações:
- o manuscrito afirma responder;
- o manuscrito responde sem reivindicar;
- o manuscrito não responde;
- o manuscrito está exposto à mesma objeção.

Depois da tabela, um parágrafo por problema das duas últimas classes, dizendo o que um parecerista faria com ele.

Em manuscritos com modelo formal, acrescente um segundo quadro, com uma linha por hipótese de vizinho que carrega resultado: vizinho | hipótese (notação e página) | resultado que depende dela | o que o manuscrito assume no lugar (linha do manuscrito). Copie as três primeiras colunas do relatório do leitor cego, sem resumir a hipótese num rótulo.

## 5. Apoios frágeis
Teses de vizinhos que o manuscrito usa como apoio e que o leitor cego tratou como premissa não testada, com a linha do manuscrito e a página do vizinho.

## 6. Contribuições sem problema correspondente

## 7. Vizinhos trazidos pelo leitor cego
Para cada um: por que é próximo, se já está na bibliografia do manuscrito, e quanto dele foi lido.

## 8. Critério externo (se houver pareceres anteriores)
- Pontos dos pareceristas que o leitor cego recuperou sem ter visto o parecer.
- Literaturas pedidas pelos pareceristas que ficaram fora da lista.

## 9. Material para o gap
Os problemas que o manuscrito afirma responder, em ordem de força. Para cada um: o problema na caracterização do leitor cego, com vizinho e página; a linha do manuscrito que afirma a resposta; e a condição sob a qual a resposta vale, quando o manuscrito a declara. Sem texto redigido para o paper.

## 10. Limites desta rodada

## 11. Itens que dependem do autor
Para cada item: o que está em jogo, as opções, e a recomendação.
```

Regras para o texto:

- Separe o que foi conferido do que é relato do agente. Para o que não foi conferido, escreva "o leitor relata" ou equivalente.
- Na seção 4, a coluna do manuscrito registra o que ele afirma. Você leu resumo, introdução e enunciados; a verificação de que a prova ou a evidência entrega fica com o autor.
- Não transforme uma leitura parcial em conclusão: se o leitor leu só o resumo de um trabalho, diga isso junto do achado.
- Na seção 11, não liste decisões como rótulos. Diga o que cada opção ganha e o que perde.
