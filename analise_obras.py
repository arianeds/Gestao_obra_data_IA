import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "obras.csv",
    encoding="latin1"
)

df["data_inicio"] = pd.to_datetime(
    df["data_inicio"]
)

df["data_prevista"] = pd.to_datetime(
    df["data_prevista"]
)

df["desvio_execucao"] = (
    df["percentual_executado"]
    - df["percentual_planejado"]
)

df["desvio_custo"] = (
    df["custo_atual"]
    - (
        df["orcamento"]
        * df["percentual_executado"]
        / 100
    )
)

df["percentual_desvio_custo"] = (
    df["desvio_custo"]
    / df["orcamento"]
    * 100
)

df["situacao_custo"] = df["desvio_custo"].apply(
    lambda x:
        "Acima do esperado"
        if x > 0
        else "Dentro do esperado"
)

df["situacao_prazo"] = df["desvio_execucao"].apply(
    lambda x:
        "Atrasada"
        if x < 0
        else "No prazo"
)

df["risco"] = df.apply(
    lambda linha:
        "Alto"
        if (
            linha["situacao_prazo"] == "Atrasada"
            and
            linha["situacao_custo"] == "Acima do esperado"
        )
        else
        "Médio"
        if (
            linha["situacao_prazo"] == "Atrasada"
            or
            linha["situacao_custo"] == "Acima do esperado"
        )
        else
        "Baixo",
    axis=1
)

df["orcamento_restante"] = (
    df["orcamento"]
    - df["custo_atual"]
)

df["percentual_custo"] = (
    df["custo_atual"]
    / df["orcamento"]
    * 100
)

df["desvio_custo_execucao"] = (
    df["percentual_custo"]
    - df["percentual_executado"]
)

df["atencao_custo"] = df[
    "desvio_custo_execucao"
].apply(
    lambda x:
        "Atenção"
        if x > 10
        else
        "Monitorar"
        if x >= 0
        else
        "Normal"
)

df = df.sort_values(
    by="desvio_custo_execucao",
    ascending=False
)

obra_critica = df.loc[
    df["desvio_custo_execucao"].idxmax()
]

print("\nOBRA MAIS CRÍTICA:")
print(obra_critica)

print("\nRESUMO EXECUTIVO")

print(
    "TOTAL DE OBRAS:",
    len(df)
)

print(
    "OBRAS ATRASADAS:",
    (df["situacao_prazo"] == "Atrasada").sum()
)

print(
    "ACIMA DO CUSTO:",
    (df["situacao_custo"] == "Acima do esperado").sum()
)

print(
    "RISCO ALTO:",
    (df["risco"] == "Alto").sum()
)

dashboard = df[[
    "obra",
    "cidade",
    "construtora",
    "orcamento",
    "custo_atual",
    "percentual_planejado",
    "percentual_executado",
    "percentual_custo",
    "desvio_custo_execucao",
    "situacao_prazo",
    "situacao_custo",
    "risco"
]]

df.to_csv(
    "obras_analisadas.csv",
    index=False,
    encoding="utf-8-sig"
)

dashboard.to_excel(
    "dashboard_obras.xlsx",
    index=False
)

print("\nARQUIVOS SALVOS COM SUCESSO!")

df.plot(
    x="obra",
    y=[
        "percentual_planejado",
        "percentual_executado"
    ],
    kind="bar"
)

plt.title(
    "Planejado x Executado por Obra"
)

plt.ylabel("Percentual (%)")
plt.xlabel("Obra")

plt.xticks(
    rotation=45
)

plt.tight_layout()

plt.show()

plt.figure(
    figsize=(10, 5)
)

plt.bar(
    df["obra"],
    df["desvio_custo_execucao"]
)

plt.title(
    "Desvio de Custo em Relação à Execução"
)

plt.ylabel("Desvio (%)")
plt.xlabel("Obra")

plt.xticks(
    rotation=45
)

plt.axhline(0)

plt.axhline(
    10,
    linestyle="--"
)

plt.tight_layout()

plt.show()

plt.figure(
    figsize=(10, 5)
)

plt.bar(
    df["obra"],
    df["orcamento"],
    label="Orçamento"
)

plt.bar(
    df["obra"],
    df["custo_atual"],
    label="Custo Atual"
)

plt.title(
    "Orçamento x Custo Atual por Obra"
)

plt.ylabel("Valor (R$)")
plt.xlabel("Obra")

plt.xticks(
    rotation=45
)

plt.legend()

plt.tight_layout()

plt.show()