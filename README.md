
# 🌎 Esperanza de Vida en el Mundo

## Análisis de indicadores de salud y desarrollo

### Descripción del proyecto

Este proyecto consiste en el desarrollo de un tablero interactivo utilizando Streamlit, con el propósito de explorar y analizar información relacionada con la esperanza de vida en diferentes países del mundo.

Se utiliza el conjunto de datos Life Expectancy Data, que contiene información sobre indicadores de salud, economía y desarrollo de distintos países.

### Objetivo

Analizar el comportamiento de la esperanza de vida mediante herramientas de visualización y estadística descriptiva, facilitando la interpretación de los resultados para apoyar la toma de decisiones.

### Herramientas utilizadas

- Python
- Streamlit
- Pandas
- Matplotlib
- Seaborn
- SciPy

### Principales hallazgos

1. El promedio general de esperanza de vida es de aproximadamente 69,22 años.
2. Los países desarrollados presentan un promedio de 79,20 años.
3. Los países en desarrollo presentan un promedio de 67,11 años.
4. La diferencia entre ambos grupos es estadísticamente significativa según la prueba t de Welch.

### Funcionalidades del tablero

- Filtro por estado de desarrollo de los países.
- Filtro por rango de esperanza de vida.
- Exploración interactiva de los registros.
- Indicadores estadísticos.
- Gráficas de barras, líneas y dispersión.
- Validación estadística e interpretación de resultados.

### Estructura del proyecto

- `app.py`: código de la aplicación.
- `Life Expectancy Data.csv`: conjunto de datos utilizado.
- `requirements.txt`: dependencias necesarias.
- `README.md`: documentación del proyecto.

### Ejecución local

1. Instalar Python.
2. Instalar las dependencias:

   `pip install -r requirements.txt`

3. Ejecutar la aplicación:

   `streamlit run app.py`

### Autora

Ana Victoria Romero Castañeda

Especialización en Ciencia de Datos y Analítica

Universidad Nacional Abierta y a Distancia (UNAD)

Año: 2026

### Dashboard publicado

Puedes consultar la aplicación interactiva en el siguiente enlace:

https://dashboard-esperanza-vida-axxdvygxlfdascf2op38jt.streamlit.app/
