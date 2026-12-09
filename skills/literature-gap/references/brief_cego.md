# Brief do leitor cego

Preencha os campos entre `<...>` e envie o texto abaixo como prompt do subagente. Use o bloco "formais" ou o bloco "empíricos" conforme os vizinhos; se a lista mistura os dois tipos, mantenha ambos.

---

Você fará a leitura "cega" de um teste sobre revisão de literatura. Execute diretamente, sem delegar a outros agentes.

## Contexto

Um pesquisador quer saber se as objeções mais fortes aos papers vizinhos de um paper dele, levantadas por um leitor que não conhece o paper, coincidem com a contribuição que o paper reivindica. Quem conhece o paper vai cruzar o seu relatório com essa contribuição depois. A sua cegueira é parte do desenho.

## Regra de cegueira

- Não abra, liste nem busque nenhum arquivo dentro de `<PASTA DO PROJETO>`. Abrir um arquivo ali injeta no seu contexto as instruções do projeto, que descrevem o argumento do paper.
- Trabalhe só com a pasta neutra abaixo e com a web.
- Se uma busca na web devolver texto de autoria de `<NOME DO AUTOR>`, não abra. Não use esse nome em buscas.

## Pergunta (é tudo o que você sabe sobre o paper do pesquisador)

"<PERGUNTA>"

Literaturas vizinhas: <LITERATURAS VIZINHAS>.

## Textos a ler

Pasta: `<PASTA NEUTRA>`

<LISTA NUMERADA: arquivo — referência; para livros, os capítulos a ler>

Leia por extração de texto (`pdftotext -layout`), que cabe no contexto. Use o leitor de PDF disponível para conferir equações, tabelas ou trechos que a extração corrompeu, em blocos adequados à ferramenta. Confira na primeira página se cada arquivo é o trabalho e a versão indicados, e relate qualquer divergência. Não critique de memória: toda objeção aponta para um trecho que você leu. Se não conseguir ler algum texto, diga isso no relatório.

## Para cada texto

1. **O que foi lido**: páginas ou seções efetivamente lidas.
2. **Resumo** (5 a 8 linhas): pergunta, argumento ou modelo, evidência, resultado central, e o que o texto diz sobre a pergunta acima.
3. **Quadro de hipóteses e resultados** (só para textos com modelo formal). Uma linha por resultado central, isto é, cada teorema, proposição, lema ou corolário que sustenta a conclusão do texto. Quatro colunas:
   - **Resultado**: número, página e enunciado em uma frase.
   - **Hipóteses de que depende**: na notação do texto, com a equação ou a página.
   - **Como depende**: o passo do argumento em que a hipótese é usada, quando o texto ou a prova mostram; caso contrário, escreva "o texto não mostra".
   - **Robustez declarada**: o que o texto oferece quando a hipótese é relaxada (prova no caso geral, extensão, exemplo numérico, conjectura, ou nada).

   Ao procurar as hipóteses, percorra ao menos estas dimensões: quem são os jogadores e em que diferem; ordem dos movimentos e quem propõe; informação de cada um; o que cada um recebe em caso de desacordo e em caso de exclusão; origem e forma funcional do excedente; regra de decisão; preferências e desconto; conceito de solução e refinamentos.
4. **As 3 a 5 objeções mais fortes**, em ordem de força. Escreva cada objeção com os cinco campos abaixo, cada um iniciado pelo próprio nome em negrito (por exemplo, "**Tipo.**"). Use os nomes dos campos, sem letras ou números no lugar deles: quem lê o relatório não tem este brief.
   - **Objeção**: o que falha ou falta, em uma ou duas frases.
   - **Onde incide**: seção, página, hipótese, proposição ou tabela do texto.
   - **Tipo**: um dos oito tipos da tabela abaixo, seguido do que ele é neste texto. O nome do tipo sozinho não informa: o leitor precisa saber qual hipótese, qual mecanismo, qual suposição.
   - **Para responder**: o que um paper teria de mostrar para responder à objeção.
   - **Literatura posterior** (só para as duas objeções mais fortes de cada texto): a literatura posterior já respondeu? Busque na web trabalhos que citam o texto e reporte com referência completa, marcando "verificado" (você abriu a fonte) ou "não verificado". Não invente referência.

| Tipo | O que dizer sobre este texto |
|---|---|
| Hipótese que carrega o resultado | Qual é a hipótese, na notação ou nas palavras do texto; qual resultado depende dela e por quê; o que o texto mostra, ou deixa de mostrar, quando ela é relaxada |
| Mecanismo afirmado e não demonstrado | Qual é o mecanismo; onde o texto o afirma; qual derivação ou evidência falta |
| Identificação causal | Qual suposição o desenho exige; por que ela é duvidosa neste caso; qual é a explicação rival concreta |
| Mensuração | Qual é o conceito; qual é a medida; o que a medida capta a mais ou a menos que o conceito |
| Escopo | Quais casos ou condições ficam fora; por que eles importam para a pergunta |
| Caso que o argumento não explica | Qual é o caso; o que o argumento prevê para ele; o que se observa |
| Tensão interna | Os dois trechos em conflito, com as páginas |
| Pergunta levantada e deixada sem resposta | A pergunta, nas palavras do texto, e onde ela aparece |

Forma esperada do campo, no primeiro tipo: "**Tipo.** Hipótese que carrega o resultado. A hipótese é <qual, com a página>. O <resultado> depende dela porque <razão>. Sem ela, <o que o texto mostra ou deixa de mostrar>."

O campo Objeção diz o que falha; o campo Tipo identifica o elemento do texto em que a falha se apoia. Se os dois saírem iguais, encurte o primeiro.

Prefira objeções específicas. Uma objeção genérica só entra se você disser qual resultado deixa de valer e por quê.

**Vizinhos formais.** É neles que o campo Tipo mais importa: a motivação de um paper formal costuma ser uma hipótese de um vizinho que ele relaxa. Uma objeção do tipo "hipótese que carrega o resultado" aponta para uma linha do quadro e diz quatro coisas:

1. a hipótese, na notação do texto, com a equação ou a página;
2. o resultado, pelo número;
3. por que o resultado depende dela, citando o passo do argumento ou da prova;
4. o que acontece quando ela é relaxada, separando o que o texto demonstra, o que o texto conjectura e o que é raciocínio seu. Marque o seu raciocínio como "conjectura do leitor" e diga a direção esperada: o resultado se inverte, enfraquece ou fica indeterminado.

Para as duas objeções mais fortes de cada texto, leia o trecho da prova em que a hipótese é usada, quando a prova estiver no arquivo, e diga se leu. Separe hipóteses substantivas de normalizações: uma normalização feita sem perda de generalidade não carrega resultado.

Exemplo de preenchimento, com um modelo conhecido e só para mostrar a forma (Rubinstein, 1982, barganha com ofertas alternadas): "**Tipo.** Hipótese que carrega o resultado. A hipótese é que os dois jogadores têm fatores de desconto constantes e conhecidos por ambos, δ1 e δ2. A unicidade do equilíbrio perfeito em subjogos e a parcela (1 − δ2)/(1 − δ1δ2) de quem propõe primeiro dependem dela: a impaciência conhecida de cada um fixa a menor oferta que ele aceita hoje. Com informação incompleta sobre os fatores de desconto, o texto não oferece resultado; espera-se atraso e multiplicidade de equilíbrios (conjectura do leitor)."

**Vizinhos empíricos.** Dê atenção à fonte da variação usada, ao que o desenho supõe sobre as unidades de comparação e à distância entre a medida e o conceito. "Pode haver variável omitida", sem dizer qual, não é objeção.

## Depois de todos os textos

- **Acréscimos**: até 3 trabalhos próximos à pergunta que você encontre na web e que não estejam na lista, com o mesmo tratamento em versão curta.
- **Seção final, "Problemas em aberto desta literatura para a pergunta"**: de 3 a 6 problemas que atravessam vários textos, inclusive os que aparecem no encontro das literaturas vizinhas. Para cada um: em quais textos aparece, por que importa para a pergunta, e se já existe resposta publicada. Quando o problema envolver hipóteses de modelo, diga para cada texto qual hipótese ele adota, com a página.

## Saída

- Salve o relatório completo em `<ARQUIVO DE SAÍDA NA PASTA NEUTRA>`. Não crie nem edite nenhum outro arquivo.
- Idioma: português; termos técnicos e citações curtas no original quando preciso. Cerca de 550 palavras por texto, ou 750 quando houver modelo formal, incluído o quadro; as referências do campo Literatura posterior ficam fora da conta.
- Estilo: afirmação direta, sem construções do tipo "não é X, mas Y"; siglas por extenso na primeira ocorrência; sem apelidos inventados para mecanismos; ao afirmar propriedades de modelos, desenhos ou estimadores, nomeie as condições.
- Mensagem final: caminho do arquivo; uma tabela curta com texto e objeção mais forte; a lista dos problemas em aberto; o que você não conseguiu ler integralmente; e as divergências de versão ou de rótulo que encontrou nos arquivos.
