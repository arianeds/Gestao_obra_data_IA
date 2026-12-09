import streamlit as st
import pandas as pd

# Configuração da página
st.set_page_config(
    page_title="Gestão de Obras",
    layout="wide"
)

df = pd.read_excel("dashboard_obras.xlsx")
def formatar_reais(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

col_filtro1, col_filtro2 = st.columns(2)

with col_filtro1:
    filtro_cidade = st.selectbox(
        "Filtrar por cidade",
        ["Todas"] + sorted(df["cidade"].unique().tolist())
    )

with col_filtro2:
    filtro_risco = st.selectbox(
        "Filtrar por risco",
        ["Todos", "Baixo", "Médio", "Alto"]
    )

if filtro_cidade != "Todas":
    df = df[df["cidade"] == filtro_cidade]

if filtro_risco != "Todos":
    df = df[df["risco"] == filtro_risco]

st.title("Sistema de Gestão de Obras")

total_obras = len(df)

execucao_media = df["percentual_executado"].mean()

obras_atrasadas = (
    df["situacao_prazo"] == "Atrasada"
).sum()

obras_alto_risco = (
    df["risco"] == "Alto"
).sum()
obras_acima_orcamento = (
    df["custo_atual"] > df["orcamento"]
).sum()
orcamento_total = df["orcamento"].sum()

custo_total = df["custo_atual"].sum()
orcamento_restante = orcamento_total - custo_total
percentual_orcamento_utilizado = custo_total / orcamento_total * 100

col1, col2, col3, col4, col5 = st.columns(5)

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Total de Obras",
    total_obras
)

col2.metric(
    "Execução Média",
    f"{execucao_media:.1f}%".replace(".", ",")
)

col3.metric(
    "Obras Atrasadas",
    obras_atrasadas
)

col4.metric(
    "Obras de Alto Risco",
    obras_alto_risco
)

col5.metric(
    "Acima do Orçamento",
    obras_acima_orcamento
)

col5, col6, col7, col8 = st.columns(4)

col5.metric(
    "Orçamento Total",
    formatar_reais(orcamento_total)
)

col6.metric(
    "Custo Atual Total",
    formatar_reais(custo_total)
)

col7.metric(
    "Orçamento Restante",
    formatar_reais(orcamento_restante)
)

col8.metric(
    "Orçamento Utilizado",
    f"{percentual_orcamento_utilizado:.1f}%".replace(".", ",")
)

st.subheader("Detalhamento das Obras")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True,
    column_config={
        "obra": "Obra",
        "cidade": "Cidade",
        "construtora": "Construtora",
        "orcamento": st.column_config.NumberColumn(
            "Orçamento",
            format="R$ %.2f"
        ),
        "custo_atual": st.column_config.NumberColumn(
            "Custo Atual",
            format="R$ %.2f"
        ),
        "percentual_planejado": st.column_config.NumberColumn(
            "Planejado",
            format="%.1f%%"
        ),
        "percentual_executado": st.column_config.NumberColumn(
            "Executado",
            format="%.1f%%"
        ),
        "percentual_custo": st.column_config.NumberColumn(
            "Custo",
            format="%.1f%%"
        ),
        "desvio_custo_execucao": st.column_config.NumberColumn(
            "Desvio Custo x Execução",
            format="%.1f%%"
        ),
        "situacao_prazo": "Situação Prazo",
        "situacao_custo": "Situação Custo",
        "risco": "Risco"
    }
)

st.divider()

# Gráfico Planejado x Executado
st.subheader("Planejado x Executado")

st.bar_chart(
    df.set_index("obra")[
        ["percentual_planejado", "percentual_executado"]
    ],
    height=500,
    use_container_width=True
)

st.divider()

# Gráfico Desvio de Custo x Execução
st.subheader("Desvio de Custo x Execução")

st.bar_chart(
    df.set_index("obra")[
        ["desvio_custo_execucao"]
    ],
    height=500,
    use_container_width=True
)

st.divider()

# Gráfico Orçamento x Custo Atual
st.subheader("Orçamento x Custo Atual")

st.bar_chart(
    df.set_index("obra")[
        ["orcamento", "custo_atual"]
    ],
    height=600,
    use_container_width=True
)

st.divider()

# Obras de Alto Risco
st.subheader("Obras de Alto Risco")

obras_risco_alto = df[df["risco"] == "Alto"][[
    "obra",
    "cidade",
    "construtora",
    "percentual_executado",
    "percentual_custo",
    "situacao_prazo",
    "situacao_custo"
]]

st.dataframe(
    obras_risco_alto,
    use_container_width=True,
    hide_index=True,
    column_config={
        "obra": "Obra",
        "cidade": "Cidade",
        "construtora": "Construtora",
        "percentual_executado": st.column_config.ProgressColumn(
            "Execução",
            min_value=0,
            max_value=100,
            format="%d%%"
        ),
        "percentual_custo": st.column_config.NumberColumn(
            "Custo",
            format="%.1f%%"
        ),
        "situacao_prazo": "Situação Prazo",
        "situacao_custo": "Situação Custo"
    }
)