# Gestão de Obras — Análise de Dados

Painel para acompanhar prazo, custo e risco de obras da construção civil, feito em Python com pandas e Streamlit.

## O que o projeto faz

- Compara o **percentual executado** de cada obra com o **planejado** e aponta as obras atrasadas.
- Compara o **custo atual** com o custo esperado para o avanço físico da obra e aponta as obras acima do esperado.
- Classifica o **risco** de cada obra:
  - **Alto**: atrasada e com custo acima do esperado
  - **Médio**: atrasada ou com custo acima do esperado
  - **Baixo**: no prazo e dentro do custo
- Mostra tudo num painel interativo, com filtros por cidade e por risco.

## Estrutura

| Arquivo | Descrição |
|---|---|
| `obras.csv` | Dados de entrada: orçamento, custo atual, datas e percentuais de cada obra |
| `analise_obras.py` | Calcula os desvios, a situação de prazo e custo e o risco; gera os arquivos abaixo e os gráficos |
| `obras_analisadas.csv` | Resultado completo da análise |
| `dashboard_obras.xlsx` | Base usada pelo painel |
| `app.py` | Painel em Streamlit |

## Indicadores do painel

- Total de obras, execução média, obras atrasadas, obras de alto risco e obras acima do orçamento
- Orçamento total, custo atual total, orçamento restante e percentual do orçamento utilizado
- Tabela detalhada de cada obra
- Gráficos de planejado x executado, desvio de custo x execução e orçamento x custo atual
- Lista das obras de alto risco

## Como rodar

Instale as dependências:

```bash
pip install pandas streamlit openpyxl matplotlib
```

Gere a análise (atualiza `obras_analisadas.csv` e `dashboard_obras.xlsx`):

```bash
python analise_obras.py
```

Abra o painel:

```bash
streamlit run app.py
```

## Dados

Os dados de `obras.csv` são fictícios e servem para demonstrar a análise.
