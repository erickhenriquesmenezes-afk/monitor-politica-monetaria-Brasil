# Monitor de Política Monetária: Selic, IPCA e Juros Reais (v2.0)
Pipeline analítico desenvolvido em Python, PostgreSQL e Power BI para acompanhar os ciclos econômicos brasileiros desde 1999, contrastando a taxa de juros real realizada (Ex-Post) com a taxa projetada pelo mercado (Ex-Ante).
![Preview do Dashboard](dashboardd.png)

---
## O que há de novo na v2.0

*  **Visão Prospectiva (Ex-Ante)**: Incorporação das expectativas de inflação para 12 meses, permitindo avaliar o grau de aperto monetário olhando para frente.
* **Análise de Spread**: Criação de indicadores de diferencial entre os juros reais projetados e efetivos para medir a ancoragem das expectativas de mercado.
* **KPIs Executivos**: Cartões dinâmicos configurados para destacar automaticamente o fechamento mais recente da base histórica.
---
## Principais Insights Analíticos
 
* **Retrato Atual (Fechamento nov/2026)**: Com a taxa básica em 13,75% a.a. frente a uma inflação acumulada de 4,82%, o Juro Real Ex-Post encerrou o período em 8,52% a.a. — um patamar fortemente restritivo. Sob a ótica prospectiva, o Juro Real Ex-Ante posicionou-se em 7,87% a.a., refletindo a expectativa de inflação de 5,45% para os próximos 12 meses.
* **Sinalização do Spread (-0,65 p.p.)**: O spread negativo de -0,65 p.p. entre o juro real esperado e o realizado mostra que o mercado projeta uma aceleração inflacionária à frente (+0,63 p.p. acima do IPCA acumulado atual), corroendo parte do aperto monetário nominal vigente e exigindo postura vigilante da autoridade monetária.
* **Antecipação de Ciclo (Ex-Ante vs. Ex-Post)**: Ao longo da série histórica, nos pontos de virada monetária, o juro real Ex-Ante reage antes do Ex-Post. Quando a inflação passada ainda está pressionada, mas o mercado já precifica desaceleração futura, o aperto real prospectivo antecipa o ciclo de cortes.
* **Defasagem e Assimetria**: Os ciclos de alta da taxa básica costumam ocorrer de forma rápida para conter choques de preços, seguidos por platôs prolongados de juro real elevado antes do início da flexibilização monetária.
* **Nota Metodológica (2001)**: Enquanto a análise Ex-Post cobre todo o regime de metas desde 1999, as curvas Ex-Ante e de Spread iniciam em julho de 2001, marco inicial da série sistemática de expectativas de 12 meses do Boletim Focus.

---
## Arquivos do Projeto
* `carregar_dados.py`: Pipeline completo de extração via API, tratamento temporal e carga no PostgreSQL.
* `monitor_politica_monetaria.pbix`: Relatório interativo com medidas DAX, cartões de KPI e gráficos comparativos.
* `dashboardd.png`: Captura atualizada do painel executivo.
---
## Principais Conclusões Analíticas 
* **Defasagem de Transmissão Monetária**: Os ciclos históricos demonstram que a resposta da Selic ocorre com atraso em relação à aceleração do IPCA, exigindo manutenção de taxas elevadas por vários trimestres para reancorar os preços.
* **Alternância de Regimes (Linha de Referência 0%)**: O gráfico de área do juro real evidencia claramente períodos de forte estimulo monetário - como o biênio 2020 - 2021, marcado por juro real negativo - seguidos por ciclos severos de aperto monetário (juro real acima de 6% a.a.) para conter a inércia inflacionária.
* **Assimetria de Ajuste**: Observa-se um padão de subida rápida de taxa básica em momentos de choque inflacionário, contrastando com ciclos de corte mais graduais e cautelosos.
* **Reflexo Fiscal e Financeiro**: Períodos prolongados de juro real fortemente positivo elevam diretamente o custo de rolagem da dívida pública indexada à Selic e aumentam a atratividade de títulos públicos pós-fixados frente a ativos de risco.

---
## Estrutura do Repositório
* `carregar_dados.py`: Script Python responsável pela limpeza, junção e carga no PostgreSQL.
* `monitor_politica_monetaria.pbix`: Arquivo completo do painel interativo no Power BI.
* `dashboard.png`: Captura de tela do relatório final.

---
## Roadmap
* [x] **v2.0**: Integrar expectativas de inflação 12M para cálculo do **Juro Real Ex-Ante** e análise de **Spread**.
* [ ] **v3.0**: Cruzar os ciclos de juro real com o custo médio e o estoque da **Dívida Pública Federal** (Tesouro Transparente).

---

## Contribuições e Feedback

Este projeto foi desenvolvido com foco na aplicação prática de arquitetura de dados (*end-to-end*), modelagem financeira e visualização em BI utilizando bases públicas brasileiras. 

Como estou em constante evolução na área de Analise de Dados e Política Financeira, **sugestões de melhoria, críticas construtivas e troca de experiências de profissionais da área são muito bem-vindas!** Sinta-se à vontade para abrir uma *Issue*, enviar um *Pull Request* ou entar em contato comigo pelo LinkedIn.
   
