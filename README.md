# Monitor de Política Monetária: Selic, IPCA e Juros Real no Brasil
Projeto de análise de dados e Business Intelligence (*end-to-end*) desenvolvido para monitorar os ciclos da política monetária brasileira, a dinâmica inflacionária e o comportamento da taxa de juros real ao longo de mais de 27 anos (335 meses).
![Preview do Dashboard](dashboardd.png)

---
## Objetivo do Projeto

Traduzir séries temporais macroeconômicas oficiais em indicadores visuais acionáveis para responder as três perguntas centrais de política financeira:
1. **Como a taxa básica de juros (Selic) reage aos choques de inflação (IPCA)?**
2. **Em quais momentos a política monetária atuou de forma expansionista (juro real negativo) ou contracionista (juro real elevado)?**
3. **Qual o impacto da defasagem monetária sobre o custo de financiamento e a alocação de capital?**
---
## Arquitetura e Stack Tecnológica 
O pipeline foi estruturado simulando um fluxo corporativo de engenharia e análise de dados:
```text
[Dados Abertos BCB (csv)]-> [Python / Pandas]-> [PostgreSQL] -> [Power BI / DAX]
```
**Fonte de Dados**: _Sistema Gerenciador de Séries Temporais (SGS) do Banco do Brasil_:

* **Série 432**: Taxa de juros - Meta Selic definida pelo Copom (% a.a.).
* **Série 433**: Índice Nacional de Preços ao Consumidor Amplo - IPCA (variação % mensal).

**ETL e Tratamento (`Python`)**: Uso das bibliotecas `pandas` e `SQLAlchemy` para padronização temporal (`YYYY-MM-01`), tratamento de tipos decimais e consolidação de bases em tabela analítica (`tb_politica_financeira`).

**Banco de Dados (`PostgreSQL`)**: Armazenamento estruturado das tabelas de staging e da tabela consolidada. 

**Modelagem e Vicualização (`Power BI`)**: Estruturação em _Star Schema_ com tabela dimensão calendário (`dCalendario`) e criação de medidas dinâmicas em `DAX`.

---
## Metodologia e Fórmulas DAX
Para garantir rigor técnico financeiro, o cálculo da inflação acumulada e do juro real evita somas simples e aplica capitalização composta:
1. **IPCA Acumulado em 12 Meses (Capitalização Composta)**
   
   Calcula o produto acumulado dos fatores mensais (1+i<sub>t</sub>) em uma janela móvel de 12 meses:

   ```dax
    IPCA Acumulado 12M =
    VAR Janela12Meses =
        DATESINPERIOD(
            dCalendario[Date], 
            MAX(dCalendario[Date], 
            -12, 
            MONTH
        ) 
    RETURN 
    CALCULATE(
        PRODUCTX(
            tb_politica_financeira, 1 + (tb_politica_financeira[ipca_mensal_pct] / 100)
            ) -1,
            Janela12Meses
            )
    ```
 2. **Taxa de Juros Real Ex-Post (Equação de Fisher)**
    
    Desconta a inflação acumulada nos últimos 12 meses da taxa nominal vigente:

    ```dax
    Juro Real Ex-Post a.a. = 
    DIVIDE(1 + [Selic Meta a.a.], 1 + [IPCA Acumulado 12M]) - 1 
    ```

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
## Próximos Passos (Roadmap v2.0)
* [ ] Integrar a expectativa de inflação para os próximos 12 meses (**Boletim Focus / Ipeadata**) para calcular o **Juro Real Ex-Ante**.
* [ ] Adicionar a série histórica da **Dívida Pública Federal (Tesouro Transparente)** para cruzar o custo médio de emissão com os ciclos da Selic.

---

## Contribuições e Feedback

Este projeto foi desenvolvido com foco na aplicação prática de arquitetura de dados (*end-to-end*), modelagem financeira e visualização em BI utilizando bases públicas brasileiras. 

Como estou em constante evolução na área de Analise de Dados e Política Financeira, **sugestões de melhoria, críticas construtivas e troca de experiências de profissionais da área são muito bem-vindas!** Sinta-se à vontade para abrir uma *Issue*, enviar um *Pull Request* ou entar em contato comigo pelo LinkedIn.
   
