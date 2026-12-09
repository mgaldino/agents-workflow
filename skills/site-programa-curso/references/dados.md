# Dados e montagem

O gerador recebe JSON UTF-8 em texto simples. Use IDs estáveis com letras minúsculas sem acento, números e hífens. Os links podem apontar a páginas HTTP ou HTTPS e a arquivos relativos à pasta publicada. Prefira links canônicos para a bibliografia e inclua cópias locais quando fizerem parte da entrega.

| Campo | Uso |
|---|---|
| `curso` | `titulo` é obrigatório. `codigo`, `nome_curto`, `periodo`, `resumo`, `situacao`, `horario` e `idioma` (`pt-BR` ou `en`) são opcionais. `horario` pode mencionar uma pausa confirmada que mereça aparecer junto ao mapa. `fonte_principal` aponta ao ID da edição em `fontes` e `ensino_url` leva ao cartão da disciplina no site pessoal. |
| `aulas` | Lista em ordem didática. Cada aula tem `id` e `titulo`. Use `rotulo`, `data` (ISO `AAAA-MM-DD`), `resumo`, `secoes`, `topicos`, `depende_de`, `leituras` e `fontes` quando disponíveis. Cursos sem calendário podem usar unidades em vez de aulas. |
| `aulas[].topicos` | Lista opcional sob a aula. Cada tópico tem `id`, `titulo` e, quando úteis, `rotulo`, `resumo`, `secoes`, `depende_de`, `leituras` e `fontes`. Use IDs distintos no conjunto de aulas e tópicos. O cartão de tópico fica sob o título e a data da aula. |
| `trilhas` | Lista opcional de objetos com `titulo` e `aulas` (IDs). Distribua cada aula exatamente uma vez. Na ausência dessa lista, o mapa mostra a ordem do programa em uma trilha. |
| `programa` | Seções com `titulo`, `itens` (parágrafos) e `fontes` opcionais. Preserve ementa, objetivos, critérios, pesos, carga horária e regras documentados. Use o mesmo formato nas seções de aula e tópico. |
| `agenda` | Datas além das aulas, como pausa, prova e entrega. Cada uma tem `data`, `titulo` e `resumo` opcional. |
| `leituras` | Obras com `id`, `titulo`, `referencia` e `url` opcionais. Em uma associação de aula ou tópico, use `id`, `trecho` opcional e `tipo` opcional (`obrigatoria` ou `complementar`). Uma leitura geral pode ser indicada na bibliografia. |
| `fontes` | Fontes com `id` e `titulo`. `versao` e `url` são opcionais. Cite a partir de aula, tópico, seção ou exercício com `id` e `trecho` opcional. |
| `pratica` | Atividades com `titulo` e `texto`. `aula` associa a um ID de aula. `solucao` oferece uma resposta expansível e `url` pode apontar para um material ou laboratório. `fontes` registra a origem do exercício. A aba aparece quando há atividades. |

Cada `depende_de` tem `id` de um nó, `tipo` (`requisito` ou `preparacao`) e `motivo` em uma frase que diga o que é reutilizado. Os caminhos indiretos são calculados no navegador. Preserve as relações diretas nos dados. Use `"sugestao": true` em aula, tópico, seção ou atividade para marcar uma contribuição proposta pelo agente ou pelo docente.

## Exemplo de formato

Este recorte ilustra uma dependência entre tópicos em duas trilhas e uma atividade com fonte.

```json
{
  "curso": {"titulo": "Introdução à análise causal", "fonte_principal": "programa"},
  "fontes": [{"id": "programa", "titulo": "Programa da disciplina", "versao": "Edição fornecida"}],
  "aulas": [
    {
      "id": "contrafactual",
      "titulo": "Resultados potenciais",
      "topicos": [{"id": "efeito-individual", "rotulo": "1A", "titulo": "Efeito causal individual"}]
    },
    {
      "id": "experimento",
      "titulo": "Experimentos aleatorizados",
      "topicos": [
        {
          "id": "comparar-grupos",
          "rotulo": "2A",
          "titulo": "Comparação de médias",
          "depende_de": [{"id": "efeito-individual", "tipo": "requisito", "motivo": "A comparação estima uma média dos efeitos individuais."}]
        }
      ]
    }
  ],
  "trilhas": [
    {"titulo": "Fundamentos", "aulas": ["contrafactual"]},
    {"titulo": "Desenhos", "aulas": ["experimento"]}
  ],
  "pratica": [
    {
      "titulo": "Comparar dois grupos",
      "aula": "experimento",
      "texto": "Calcule a diferença de médias e explique o que ela estima.",
      "fontes": [{"id": "programa", "trecho": "Unidade 2"}]
    }
  ]
}
```

## Monte ou atualize

Guarde `dados-curso.json` junto aos fontes do curso. Use o caminho de `gerar_site.py` relativo à instalação da skill.

```sh
python3 /caminho/da/skill/scripts/gerar_site.py dados-curso.json site-curso
python3 -m http.server 8765 --bind 127.0.0.1 --directory site-curso
```

Abra `http://127.0.0.1:8765/` ou use uma porta livre. O HTML também pode ser aberto direto do disco. Copie os materiais autorizados para a pasta do site e cheque os links relativos. As rotas `#mapa/<id>` abrem os detalhes de aulas e tópicos. `#programa`, `#pratica` e `#leituras` ligam as seções correspondentes.

Acrescente `--validar` para checar o JSON sem gerar. Use `--somente-dados` para recalcular o `curso.js` em uma pasta de site existente. Isso preserva HTML, CSS, JavaScript da interface e materiais locais. Tópicos e prática precisam da interface atualizada para aparecer em um site antigo. Para atualizar o desenho de uma versão antiga, gere a base nova em uma pasta de teste com os mesmos dados, compare o resultado e adapte os ajustes do curso.
