# Mini proyecto de análisis de datos en Python

Proyecto corto y presentable para una postulación a un puesto junior o semi-senior en análisis de datos.

## Qué demuestra

- Limpieza y transformación de datos con Python y pandas.
- Consultas SQL sobre una base local en SQLite.
- Visualización de métricas clave con matplotlib y seaborn.
- Pensamiento analítico: definición de KPIs, comparación por categoría, evolución temporal y ranking de productos.

## Requisitos técnicos que suelen buscar

Si tu objetivo es postularte a un rol de Data Analyst, normalmente esperan ver estas bases:

- Python: pandas, lectura de archivos, limpieza, agregaciones y scripting reproducible.
- SQL: SELECT, JOIN, GROUP BY, CTEs y, si puedes, window functions.
- Visualización: matplotlib, seaborn o plotly para contar una historia con los datos.
- Lógica analítica: formular hipótesis, comparar segmentos, detectar tendencias y explicar hallazgos.
- Orden y comunicación: código legible, resultados claros y un README que explique qué hiciste.

## Estructura del proyecto

- `data/ventas_muestra.csv`: dataset de ejemplo.
- `src/analisis_ventas.py`: script principal de análisis.
- `outputs/`: gráficos y resúmenes generados al ejecutar el script.

## Cómo ejecutar

1. Crear un entorno virtual.
2. Instalar dependencias.
3. Ejecutar el script principal.

```bash
pip install -r requirements.txt
python src/analisis_ventas.py
```

## Preguntas que responde el análisis

- ¿Qué categoría genera más ingresos?
- ¿Cómo evoluciona la facturación mes a mes?
- ¿Cuáles son los productos más rentables?
- ¿Qué canal de venta aporta más valor promedio por pedido?

## Idea para mejorar el portfolio

- Agregar un dashboard en Streamlit.
- Incluir pruebas básicas de calidad de datos.
- Usar un dataset real de Kaggle o de una API pública.
- Publicar conclusiones en un notebook o PDF ejecutivo.