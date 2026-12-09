---
name: site-programa-curso
description: Criar ou atualizar o site navegável de uma disciplina a partir do programa vigente, com mapa por aulas e tópicos, dependências pedagógicas e prática. Usa a FLS 6589 aprovada como referência de design e navegação.
---

# Site de programa de curso

Use a [FLS 6589](https://mgaldino.github.io/ensino/fls6589/) como referência aprovada. A abertura apresenta o curso brevemente e leva direto ao mapa. O aluno encontra a próxima aula, entende onde cada tópico é usado e abre os detalhes quando precisa. Leia [design-ux.md](references/design-ux.md) ao criar ou revisar a interface. O modelo em `assets/site/` já aplica esse desenho.

## Parta do programa vigente

- Confira disciplina, turma, período e edição. Preserve títulos, datas, pausas, pesos, entregas, regras e leituras aprovadas. Em caso de divergência, consulte a fonte indicada e a decisão docente mais recente.
- Organize o mapa por unidades documentadas. Subdivida aulas em tópicos quando isso ajudar a explicar dependências ou atividades distintas. Use rótulos curtos como 1A e 1B quando fizerem sentido para o programa. Cada aula aparece uma vez, com os tópicos abaixo do título e da data.
- Ligue conceitos que o aluno de fato reutiliza. Registre as dependências diretas com seus motivos e deixe o mapa mostrar os caminhos completos nos dois sentidos. Distinga requisito de preparação sugerida. Se o programa só informa ordem, represente a ordem sem inferir dependências.
- Nas páginas de detalhe, mostre o que o aluno precisa preparar ou fazer, com leituras, trechos e fontes no ponto de uso. Preserve o idioma e os nomes originais dos materiais. Identifique complementos propostos com uma marca discreta no lugar em que aparecem.

## Geração e edição

- Leia [dados.md](references/dados.md) para o formato do JSON. Guarde os dados junto aos fontes do curso. Use `scripts/gerar_site.py` para montar o site local em HTML, CSS e JavaScript. Em um site existente, confira a estrutura e aplique as mudanças aos arquivos de interface que o curso já usa.
- Separe **Prática** da abertura. Se houver exercícios, revisão de base ou laboratório, agrupe-os ali e leve o aluno até eles a partir do tópico pertinente. Ao adaptar um exercício, identifique sua origem e confira solução, cálculos e referências.
- Use `--somente-dados` para alterar os dados de um site existente que já usa o gerador. Uma revisão de interface em um site antigo requer adaptar seus arquivos de interface. A geração completa cria uma pasta nova.

## Conferência e entrega

Compare o site com o programa e teste no navegador a abertura, as conexões, o detalhe, o retorno ao mapa e os materiais. Confira a primeira tela em desktop e celular. Teste o primeiro e segundo toques na mesma caixa, a troca de destaque e o foco por teclado. As orientações e o exemplo 2B da FLS 6589 estão no [guia visual](references/design-ux.md).

Entregue os fontes e uma prévia local para revisão. Publicação e compartilhamento seguem o destino e a autorização do usuário. Se o curso fizer parte de um site de ensino, ligue os dois pelo cartão da disciplina e pelo rodapé do curso.
