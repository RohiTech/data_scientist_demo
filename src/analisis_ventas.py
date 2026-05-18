from __future__ import annotations

import sqlite3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "ventas_muestra.csv"
OUTPUT_DIR = ROOT / "outputs"


def cargar_datos() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["revenue"] = df["units"] * df["unit_price"]
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    return df


def correr_consultas_sql(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    conexion = sqlite3.connect(":memory:")
    df.to_sql("ventas", conexion, index=False, if_exists="replace")

    consultas = {
        "ingresos_por_categoria": """
            SELECT category, ROUND(SUM(revenue), 2) AS ingresos
            FROM ventas
            GROUP BY category
            ORDER BY ingresos DESC
        """,
        "ingresos_mensuales": """
            SELECT month, ROUND(SUM(revenue), 2) AS ingresos
            FROM ventas
            GROUP BY month
            ORDER BY month
        """,
        "top_productos": """
            SELECT product, ROUND(SUM(revenue), 2) AS ingresos
            FROM ventas
            GROUP BY product
            ORDER BY ingresos DESC
            LIMIT 5
        """,
        "ticket_promedio_por_canal": """
            SELECT channel, ROUND(AVG(revenue), 2) AS ticket_promedio
            FROM ventas
            GROUP BY channel
            ORDER BY ticket_promedio DESC
        """,
    }

    resultados = {nombre: pd.read_sql_query(sql, conexion) for nombre, sql in consultas.items()}
    conexion.close()
    return resultados


def guardar_graficos(df: pd.DataFrame, resultados: dict[str, pd.DataFrame]) -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")

    fig, ax = plt.subplots(figsize=(9, 5))
    sns.barplot(data=resultados["ingresos_por_categoria"], x="category", y="ingresos", ax=ax, color="#2F6B9A")
    ax.set_title("Ingresos por categoría")
    ax.set_xlabel("Categoría")
    ax.set_ylabel("Ingresos")
    plt.tight_layout()
    fig.savefig(OUTPUT_DIR / "ingresos_por_categoria.png", dpi=160)
    plt.close(fig)

    figura, eje = plt.subplots(figsize=(10, 5))
    sns.lineplot(data=resultados["ingresos_mensuales"], x="month", y="ingresos", marker="o", ax=eje)
    eje.set_title("Evolución mensual de ingresos")
    eje.set_xlabel("Mes")
    eje.set_ylabel("Ingresos")
    eje.tick_params(axis="x", rotation=45)
    plt.tight_layout()
    figura.savefig(OUTPUT_DIR / "ingresos_mensuales.png", dpi=160)
    plt.close(figura)

    figura, eje = plt.subplots(figsize=(9, 5))
    sns.barplot(data=resultados["top_productos"], y="product", x="ingresos", ax=eje, color="#0F766E")
    eje.set_title("Top 5 productos por ingresos")
    eje.set_xlabel("Ingresos")
    eje.set_ylabel("Producto")
    plt.tight_layout()
    figura.savefig(OUTPUT_DIR / "top_productos.png", dpi=160)
    plt.close(figura)

    resumen = df.groupby("channel", as_index=False)["revenue"].agg(ventas_totales="sum", pedidos="count")
    resumen.to_csv(OUTPUT_DIR / "resumen_canales.csv", index=False)


def imprimir_hallazgos(resultados: dict[str, pd.DataFrame], df: pd.DataFrame) -> None:
    total_ingresos = df["revenue"].sum()
    categoria_top = resultados["ingresos_por_categoria"].iloc[0]
    mes_top = resultados["ingresos_mensuales"].iloc[resultados["ingresos_mensuales"]["ingresos"].idxmax()]
    canal_top = resultados["ticket_promedio_por_canal"].iloc[0]

    print(f"Ingresos totales: {total_ingresos:.2f}")
    print(f"Categoría líder: {categoria_top['category']} con {categoria_top['ingresos']:.2f}")
    print(f"Mes con más ingresos: {mes_top['month']} con {mes_top['ingresos']:.2f}")
    print(f"Canal con mayor ticket promedio: {canal_top['channel']} con {canal_top['ticket_promedio']:.2f}")


def main() -> None:
    df = cargar_datos()
    resultados = correr_consultas_sql(df)
    guardar_graficos(df, resultados)
    imprimir_hallazgos(resultados, df)
    print(f"\nGráficos y resúmenes guardados en: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
