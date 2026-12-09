# Design e navegação

A [FLS 6589 publicada](https://mgaldino.github.io/ensino/fls6589/) é a referência do usuário para esta skill. O [snapshot aprovado dos arquivos](https://github.com/mgaldino/mgaldino.github.io/tree/cdcd9fcff7fec4c88d74057a79ade18b386bc4a7/ensino/fls6589) permite conferir a interface com o gesto de dois toques. Use o [LeanMath](https://www.leanmath.ai/#roadmap) como inspiração de hierarquia e espaço. Adapte o modelo da skill com o conteúdo e a organização da disciplina de destino.

## Abertura e hierarquia

- A primeira visita abre com fundo branco puro, `#fff`. O botão do cabeçalho oferece modo escuro e guarda a escolha para o curso.
- Cabeçalho compacto com nome curto e navegação segmentada. A área selecionada tem um fundo leve. A abertura contém contexto do curso, um título contido, uma apresentação curta, um botão principal e um link secundário de texto para o mapa.
- Coloque o mapa logo abaixo da abertura. Priorize as aulas na primeira tela. Reserve busca, textos longos, bibliografia e programa completo para controles ou páginas com uma função clara. Agrupe a data com o título da aula.
- Para calibrar no desktop, a FLS 6589 usa título principal de 33 px, título do mapa de 24 px e texto dos cartões de cerca de 14 px, com 7 px de vão vertical e 30 px entre colunas a 1280 px. Use esses valores como referência, ajustando para títulos mais longos e para as telas do curso. Nas telas estreitas, preserve texto legível e alvos de toque de pelo menos 44 px de altura.
- Nas três trilhas da FLS 6589, as colunas continuam lado a lado no celular. Preserve até três colunas quando o conteúdo couber. Com mais trilhas, reorganize os grupos ou ofereça um percurso acessível sem rolagem horizontal na página. Teste títulos reais e datas em telas estreitas.

## Conexões e navegação

- Mostre cartões compactos, com borda leve e espaço visível entre cartões e colunas. Exiba cabeçalho, data e tópicos de cada aula juntos. Quando não houver subdivisão, deixe um cartão por aula.
- Desenhe os caminhos ao passar o cursor, focar por teclado ou tocar. Use linhas contínuas em azul para o que o tópico retoma e em cinza para o que depende dele. Use tons discretos para caminhos indiretos e o destaque mais nítido para os vínculos imediatos. Escreva **Retoma** e **Usado em** na descrição para que as cores tenham um equivalente textual. Mostre o motivo e o tipo da relação no detalhe.
- Em telas de toque, o primeiro toque no cartão destaca as conexões e mantém o mapa. O segundo na mesma caixa abre o tópico. Tocar em outra caixa muda a seleção. Evite deslocar o cartão entre os dois toques. O modelo usa um clique ou Enter para abrir no desktop e reserva espaço para a orientação curta de toque.
- Mantenha endereços diretos para detalhes e um retorno ao mapa que recupere o cartão. Na FLS 6589, o teste de referência é focar ou tocar **2B · Melhores respostas e Nash puro**. O destaque alcança dois tópicos anteriores e vinte posteriores, incluindo **7A · Hotelling–Downs e eleitor mediano**. O aluno abre 2B no segundo toque.

## Conteúdo complementar e ensino

- A aba Prática contém exercícios, revisão de pré-requisitos e laboratórios pertinentes. Na FLS 6589, isso inclui o laboratório do eleitor mediano, revisão de Bayes e exercícios com origem identificada. Use o conteúdo correspondente da disciplina de destino.
- Quando for útil propor uma adição, marque **Sugestão** em âmbar leve no tópico, seção ou exercício. Registre o motivo àquele ponto do curso. O programa, as avaliações e as leituras continuam vinculados à edição consultada.
- Ao integrar a um site de ensino, coloque o cartão da disciplina na seção correspondente, com o link direto do curso. Use **← Ensino** no rodapé do curso para voltar ao cartão. Preserve o funcionamento de links a partir de um subdiretório.

## Conferência no navegador

Confronte a abertura e o mapa com a referência em larguras representativas. Use, por exemplo, 778 × 573 px para uma primeira tela de desktop e 390 × 740 px para celular. Verifique a posição do mapa, títulos legíveis, datas, os três grupos visíveis quando aplicável e a ausência de recorte ou rolagem horizontal. Abra a ficha a partir de um cartão e volte ao mapa. Para validar o gesto, use toque real, emulação com toque ou um teste com eventos de toque no navegador. Confira pré-requisitos e usos posteriores em tópicos de diferentes trilhas, incluindo os caminhos indiretos. Quando a publicação for autorizada, abra a URL pública e confira que o HTML, o CSS e o JavaScript correspondem à versão testada, inclusive se o navegador já tiver arquivos da versão anterior.
