---
name: literature-gap
description: Encontrar, nos papers vizinhos da literatura, os problemas que servem de motivação para um paper do autor. Lança um leitor que conhece só a pergunta de pesquisa do paper (não o argumento nem os resultados), que lê os vizinhos e lista as objeções mais fortes a cada um e os problemas em aberto; depois confere as citações contra os PDFs e cruza os problemas com a contribuição que o manuscrito reivindica. Use sempre que o usuário quiser melhorar o gap ou a motivação de um paper, posicionar a contribuição diante da literatura, ou saber se a contribuição seria visível para um parecerista, e quando disser coisas como "gap da literatura", "motivação do paper", "problemas dos papers vizinhos", "contra-argumentos da literatura", "literature gap", "motivate the paper", mesmo sem citar a skill. Não use para revisão sistemática de literatura (lit-review), para reescrever a introdução (rewrite-introduction) nem para parecer sobre o paper (review-paper, edmans-review).
---

# Gap a partir dos problemas da literatura

A motivação de um paper é mais forte quando o problema que ele resolve já está visível nos trabalhos vizinhos: uma hipótese que carrega o resultado, uma pergunta que o vizinho levanta e deixa sem resposta, um caso que ele não explica. Esta skill parte do manuscrito do autor e procura esses problemas nos vizinhos.

Quem lê os vizinhos é o **leitor cego**: um subagente que conhece só a pergunta de pesquisa do paper. Ele critica cada vizinho e lista os problemas em aberto da literatura para aquela pergunta. A cegueira tem uma função. Um leitor que conhece o argumento tende a ler os vizinhos na forma que convém ao paper. Quando uma objeção do leitor cego coincide com a contribuição do manuscrito, o gap é visível para quem não conhece o paper, que é a situação de um parecerista.

Quem conhece o manuscrito é o coordenador, ou seja, você, que executa a skill. O coordenador prepara os insumos, confere as citações e cruza os problemas do leitor cego com a contribuição reivindicada.

## Termos

- **Vizinho**: trabalho da literatura contra o qual o manuscrito se posiciona.
- **Pasta neutra**: pasta fora do projeto, com os PDFs dos vizinhos, de onde o leitor cego lê.
- **Pergunta**: a pergunta de pesquisa do manuscrito, sem a resposta.

## Escopo

A skill produz relatórios. Ela não edita o manuscrito nem outros arquivos do projeto e não redige texto para o paper: quem decide o que entra e quem escreve é o autor. Salve cada relatório completo em `quality_reports/` do projeto antes de resumir qualquer coisa na conversa.

## Argumentos

- `--vizinhos autor` (padrão): a lista vem do manuscrito e dos pareceres já recebidos, e o leitor cego acrescenta até três trabalhos.
- `--vizinhos agente`: um agente que só conhece a pergunta escolhe os vizinhos. Serve para medir o quanto a lista do autor herda o enquadramento dele. Este modo ainda não foi testado.

## Processo

### 1. Ler o manuscrito e extrair três coisas

Leia o abstract, a introdução, a seção de literatura e os enunciados dos resultados. Anote:

1. **A pergunta**, numa frase, sem a resposta e sem o movimento característico do paper.
2. **A contribuição reivindicada**, com as palavras do manuscrito e a linha em que aparece. Ela fica guardada para o passo 8.
3. **Os trabalhos citados na introdução e na seção de literatura**, com a contagem de citações de cada um no manuscrito e o papel que cumprem no posicionamento.

Consulte também os registros do projeto (dashboard, notas de decisão, planos recentes) para saber se a pergunta ou a contribuição mudaram depois da versão do manuscrito. Se houver uma formulação mais recente, anote as duas. A escolha entre elas é do autor e vai para o passo 5: ela define a lista de vizinhos e o que o teste consegue responder.

### 2. Montar a lista de vizinhos

Escolha de seis a dez vizinhos, cobrindo cada literatura em que o manuscrito se posiciona. Fontes, nesta ordem:

1. Os trabalhos de que o manuscrito mais depende para se posicionar.
2. Trabalhos e literaturas que pareceristas ou revisões anteriores pediram. Procure cartas de decisão e pareceres no projeto e colha deles apenas nomes de trabalhos e de literaturas. Sem esta fonte, uma literatura que o autor não citou fica fora do teste: na primeira aplicação, a literatura que o parecerista pediu e o manuscrito não cobria não foi encontrada.
3. Até três trabalhos que o leitor cego encontre sozinho (entra no brief dele).

Deixe fora os textos do próprio autor, mesmo quando estiverem na pasta de referências do projeto: eles expõem o argumento. Para cada vizinho, registre de qual fonte ele veio. Se a pergunta escolhida não for a do manuscrito, a lista deixa de ser a do autor; diga isso ao mostrá-la.

No modo `--vizinhos agente`, lance antes um agente que recebe só a pergunta e devolve de oito a dez trabalhos próximos, com uma linha de justificativa cada. Mostre ao autor as duas listas lado a lado; os trabalhos que o agente considera próximos e o manuscrito não cita já são um resultado.

### 3. Reunir os textos na pasta neutra e conferir cada um

Localize os PDFs nas referências do projeto, na biblioteca indicada pelo autor ou em fontes abertas. Busque pelo título e confirme o documento antes de usá-lo. Copie os PDFs para uma pasta neutra fora do projeto, com nomes limpos do tipo `1_Autor_Ano.pdf`.

A pasta neutra existe por um motivo concreto: quando um agente abre um arquivo dentro da pasta de um projeto, o ambiente pode carregar instruções de projeto, que podem descrever o argumento e os resultados do paper. Um leitor cego que lê os PDFs dentro do projeto deixa de ser cego. Pelo mesmo motivo, guarde as suas anotações do passo 1 em outra pasta, fora da pasta neutra.

Antes de lançar o leitor, abra a primeira página de cada PDF e confirme autor, ano e versão. Arquivos de biblioteca frequentemente são working papers de anos anteriores ou capítulos com rótulo errado. Anote as divergências; elas vão para o relatório, porque afetam as páginas citadas.

Para livros e resenhas longas, indique os capítulos ou seções a ler. Quando houver apenas uma versão aberta, registre a fonte e confira se corresponde ao trabalho estudado. Quando o texto faltar, mantenha essa ausência no relatório.

### 4. Escrever a pergunta para o leitor cego

O leitor cego recebe a pergunta e os nomes das literaturas vizinhas. Releia o texto procurando pistas do argumento: ele não deve conter a resposta do paper nem justapor os dois ingredientes que o paper combina. Registre o texto literal entregue, para que o relatório final possa dizer quais achados do leitor cego tinham pista e quais não tinham.

### 5. Fixar as entradas da leitura

Registre a pergunta, a origem e a versão de cada PDF. A lista define o alcance da leitura. Se a escolha da pergunta mudar o teste ou a rodada exigir gasto ou acesso fora do que foi autorizado, apresente a decisão ao autor.

### 6. Lançar o leitor cego

Use um leitor em contexto novo com o [brief](references/brief_cego.md) preenchido, restrito à pergunta e aos PDFs da pasta neutra. Quando o ambiente não puder isolar o leitor, registre a limitação e entregue somente o que foi conferido, com o método identificado.

- **Modelo.** Escolha um modelo que consiga interpretar os PDFs com a precisão que as objeções e citações exigem. Considere o tamanho do corpus ao estimar o custo.
- **O leitor cego não abre a pasta do projeto** e grava o relatório na pasta neutra. Copie o relatório para `quality_reports/` do projeto quando ele terminar.

Enquanto o leitor trabalha, não leia os vizinhos por conta própria. O cruzamento do passo 8 se apoia na caracterização feita pelo leitor cego; se você ler os vizinhos antes, passa a lê-los com o argumento do paper em mente.

### 7. Conferir as citações por amostragem

Leia o relatório inteiro. Antes de conferir citações, confira a forma, porque um relatório com rótulos soltos não serve ao autor:

- Cada objeção traz os campos com nome, e o campo Tipo diz qual hipótese, mecanismo ou suposição está em causa naquele texto. Na primeira aplicação o relatório trazia só o rótulo ("Hipótese que carrega o resultado."), e o autor apontou que isso não dizia qual era a hipótese.
- Em vizinhos com modelo formal, onde isso pesa mais, há um quadro de hipóteses e resultados, e cada objeção do tipo "hipótese que carrega o resultado" traz quatro coisas: a hipótese na notação do texto, com equação ou página; o resultado pelo número; por que o resultado depende dela; e o que acontece quando ela é relaxada, com a parte que é raciocínio do leitor marcada como conjectura.
- Teste mecânico para achar rótulos soltos: `grep -o -E '\*\*Tipo\.\*\*[^*]*' relatorio.md | awk 'NF < 18'` lista os campos Tipo com menos de dezoito palavras.

Se algum item falhar, devolva o relatório ao mesmo leitor pelo mecanismo disponível e peça que complete antes de seguir. Não complete você mesmo a partir do manuscrito: o campo tem de sair da leitura do vizinho.

Em vizinhos formais, inclua na conferência do passo seguinte os pares de hipótese e resultado: abra o enunciado do teorema e veja se a hipótese apontada está lá ou no modelo.

Depois confira ao menos dez afirmações contra o texto dos PDFs (`pdftotext -layout` e `grep` pelo trecho citado), dando prioridade às que sustentam o cruzamento do passo 8. Confira também, no manuscrito e no arquivo de bibliografia, se os trabalhos que o leitor trouxe de fora já são citados.

Diga no relatório final o que foi conferido e o que ficou sem conferência (números de página, literatura posterior, cálculos do agente). Um relatório fluente e com números de página não é evidência de que a página diz aquilo.

### 8. Cruzar os problemas com a contribuição

Com a contribuição anotada no passo 1 em mãos, classifique cada problema em aberto e cada objeção forte do relatório:

- **O manuscrito afirma responder**: é o núcleo do gap. Cite o problema na caracterização do leitor cego, com a página do vizinho, e a linha do manuscrito que afirma a resposta. Como você leu resumo, introdução e enunciados, escreva "o manuscrito afirma" e deixe para o autor atestar se a prova ou a evidência entrega.
- **O manuscrito responde sem reivindicar**: gap que o autor talvez não esteja usando.
- **O manuscrito não responde**: antecipação de pareceristas, limitações a declarar e vizinhos a ler.
- **O manuscrito está exposto à mesma objeção**: o achado mais importante quando aparece. Diga-o sem atenuar.

Registre ainda:

- **Apoios frágeis**: teses de vizinhos que o manuscrito usa como apoio e que o leitor cego tratou como premissa não testada. Um parecerista pode usá-las contra o paper.
- **Contribuições sem problema correspondente**: resultados que o manuscrito reivindica e que nenhum problema levantado motiva.
- Para cada item, se o achado tinha pista na pergunta entregue.

Você conhece o manuscrito, e o risco aqui é ler um problema como respondido porque isso convém ao paper. Na dúvida, classifique como "não responde" e explique a dúvida.

Se houver pareceres anteriores, leia-os agora e use-os como critério externo: quais pontos o leitor cego recuperou sem ter visto o parecer, e quais literaturas pedidas ficaram fora da lista.

### 9. Relatório de cruzamento e resumo ao autor

Escreva o relatório seguindo `references/relatorio.md` e salve em `quality_reports/` do projeto. Depois resuma na conversa: os problemas em aberto, quais o manuscrito afirma responder, o que foi e o que não foi conferido, e os itens que dependem do autor.

Para cada item que depende do autor, diga o que está em jogo. Uma lista de rótulos não permite decidir.

## Arquivos de saída

Na pasta `quality_reports/` do projeto, com a data do dia:

- `YYYY-MM-DD_literature-gap_cego.md`: o relatório integral do leitor cego.
- `YYYY-MM-DD_literature-gap_cruzamento.md`: desenho da rodada, conferência das citações e cruzamento com a contribuição.

## Custo

O custo cresce com o número e a extensão dos textos. Indique o volume previsto quando a decisão depender desse custo.

## Limites a declarar em todo relatório

- A lista de vizinhos do modo `autor` herda o enquadramento do autor.
- A pergunta entregue ao leitor cego pode conter pistas; o relatório deve dizer quais achados tinham pista.
- Uma rodada não mede quanto os resultados variam entre rodadas.
- O leitor lê capítulos selecionados e, em geral, não lê provas nem apêndices.
- O cruzamento é feito pelo coordenador, que leu resumo, introdução e enunciados do manuscrito.

## Estilo dos relatórios

O brief já pede isto ao leitor, e o relatório de cruzamento segue o mesmo padrão: afirmação direta; siglas por extenso na primeira ocorrência; sem apelidos inventados para mecanismos; em afirmações sobre identificação causal, desenhos ou propriedades de modelos, nomear as condições sob as quais valem.
