---
name: formal-model-presentation
description: Diagnosticar como apresentar resultados formais em papers de CP/RI, escolhendo recursos expositivos conforme a importância e o tipo de resultado.
---

# Apresentação de resultados formais

Diagnostique a exposição de resultados existentes e recomende mudanças concretas. Esta skill entrega orientação; aplique mudanças ao manuscrito somente se o pedido também incluir implementação. Preserve hipóteses, conclusões, evidência e a contribuição pretendida.

## Escopo

Use o manuscrito e os resultados indicados (`--result P1` limita o diagnóstico a P1 e seu contexto necessário). Para diagnóstico integral, inventarie os resultados, suas dependências e a função de cada um: proposição central, extensão, corolário, lema auxiliar ou identidade técnica. Leia o modelo e as provas necessárias para interpretar o escopo, sem iniciar novas derivações fora do pedido.

## Avaliação proporcional

Considere nove recursos expositivos. A aplicabilidade e o benefício vêm antes de classificar uma ausência como problema. Para cada recurso, use:

- `PRESENT`: cumpre a função necessária.
- `PARTIAL`: aplicável e útil, mas incompleto.
- `MISSING`: aplicável e necessário à compreensão, porém ausente.
- `NOT_APPLICABLE`: o tipo de resultado não comporta o recurso; explique por quê.
- `LOW_BENEFIT`: possível, mas acrescenta pouco, repete material existente ou tem custo expositivo desproporcional; explique por quê.

Uma proposição central pode justificar figura e exemplo; um lema auxiliar pode estar bem apresentado com enunciado, função e prova localizada. Um mesmo exemplo, figura ou parágrafo pode atender vários resultados. Não multiplique elementos apenas para preencher a checklist.

| Recurso | Decisão que orienta seu uso |
|---|---|
| Condição ou fronteira interpretável | Exponha a condição efetivamente provada. Use forma fechada quando disponível e esclarecedora; representação implícita pode ser adequada. Preserve a distinção entre condição suficiente, necessária e equivalência. |
| Estática comparativa | Priorize os parâmetros que esclarecem o mecanismo e a contribuição. Identifique efeitos condicionais/ambíguos e parâmetros irrelevantes. Não exija derivadas de todo parâmetro para cada lema. |
| Diagrama de regiões | Use quando fronteiras ou interações em parâmetros forem parte do argumento. Compartilhe figuras relacionadas; não invente eixos para resultados sem essa estrutura. |
| Domínio ou janela paramétrica | Esclareça onde o resultado vale usando o domínio provado. Uma varredura numérica não demonstra validade em um conjunto aberto, e uma janela adicional pode ser redundante quando o teorema já é geral. |
| Tabela de margens | Útil para uma calibração com várias restrições de viabilidade. Dispense em identidades, provas gerais sem calibração ou quando a figura já informa a distância à fronteira. |
| Intuição verbal | Explique o mecanismo das proposições centrais. A posição antes/depois do enunciado deve servir a narrativa. Para lema auxiliar, uma frase sobre sua função pode bastar. |
| Exemplo trabalhado | Use quando tornar a lógica abstrata compreensível. Pode ser compartilhado e aparecer na posição apropriada; não force números ou uma aplicação para todo resultado. |
| Interpretação substantiva | Relacione jogadores, ações e parâmetros às questões do paper onde isso informa a aplicação. Não repita a mesma correspondência em cada lema nem invente evidência empírica. |
| Localização da prova | Torne a prova localizável. Apêndice é útil para detalhes extensos; uma prova curta ou um passo explicativo no corpo pode ser adequado ao argumento e ao gênero. |

Para recomendações que exijam cálculo, diferencie resultado já provado, conta executada e trabalho proposto. Mantenha cálculos em scripts separados; figuras e tabelas devem ter numeração, caption, eixos e unidades pertinentes. A ausência de um recurso opcional não reduz a avaliação científica do resultado.

## Entrega

Salve o diagnóstico integral em `quality_reports/YYYY-MM-DD_formal-model-presentation.md`, salvo formato pedido diferente. Para um único resultado, entregue uma avaliação proporcional à dúvida.

Inclua fonte/versão, resultados cobertos e prioridades por benefício para o leitor. Use uma tabela `resultado | função | recurso | status | evidência/localizador | ação ou justificativa` quando facilitar a comparação. Não converta os nove recursos em uma pontuação mecânica de completude.

Se agregar contagens, mostre separadamente `NOT_APPLICABLE` e `LOW_BENEFIT`; exclua-os do denominador de lacunas. Especifique o denominador usado. Recomende apenas acréscimos que tragam compreensão, precisão ou organização concreta.
