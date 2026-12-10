import streamlit as st
import pandas as pd

from scipy.stats import ttest_ind

# Configuración de la página
st.set_page_config(
    page_title="Esperanza de Vida en el Mundo",
    page_icon="🌎",
    layout="wide"
)

# Título
st.title("🌎 Esperanza de Vida en el Mundo")
st.subheader("Análisis de indicadores de salud y desarrollo")

# Cargar dataset
df = pd.read_csv("Life Expectancy Data.csv")
df.columns = df.columns.str.strip()

# Exploración inicial
st.success("¡Dataset cargado correctamente!")

col1, col2, col3 = st.columns(3)

col1.metric("Total de registros", f"{len(df):,}")
col2.metric("Número de variables", len(df.columns))
col3.metric("Países", df["Country"].nunique())

# Filtros
st.sidebar.header("Filtros de exploración")

estados = sorted(df["Status"].dropna().unique())

estado_seleccionado = st.sidebar.multiselect(
    "Selecciona el estado del país:",
    options=estados,
    default=estados
)

vida_min = float(df["Life expectancy"].min())
vida_max = float(df["Life expectancy"].max())

rango_vida = st.sidebar.slider(
    "Rango de esperanza de vida:",
    min_value=vida_min,
    max_value=vida_max,
    value=(vida_min, vida_max)
)

# Aplicar filtros
df_filtrado = df[
    (df["Status"].isin(estado_seleccionado)) &
    (df["Life expectancy"].between(rango_vida[0], rango_vida[1]))
]

# Mostrar resultados
st.write("### Exploración de los datos")

st.metric("Registros después de aplicar filtros", len(df_filtrado))

st.write("### Primeros registros")
st.dataframe(df_filtrado.head(10), use_container_width=True)
# =====================================
# VISUALIZACIONES
# =====================================


# =====================================
# MÉTRICAS ESTADÍSTICAS
# =====================================

st.write("## Indicadores generales")

col1, col2, col3 = st.columns(3)

promedio = df_filtrado["Life expectancy"].mean()
desviacion = df_filtrado["Life expectancy"].std()
cantidad = len(df_filtrado)

col1.metric("Esperanza de vida promedio", f"{promedio:.2f} años")
col2.metric("Desviación estándar", f"{desviacion:.2f}")
col3.metric("Registros analizados", f"{cantidad:,}")

st.write("## Análisis visual de los datos")

# Gráfica 1: Esperanza de vida por estado
st.write("### 1. Esperanza de vida según el estado del país")

promedio_estado = (
    df_filtrado.groupby("Status")["Life expectancy"]
    .mean()
    .reset_index()
)

st.bar_chart(
    promedio_estado,
    x="Status",
    y="Life expectancy"
)

# Gráfica 2: Evolución de la esperanza de vida
st.write("### 2. Evolución de la esperanza de vida a través de los años")

evolucion = (
    df_filtrado.groupby("Year")["Life expectancy"]
    .mean()
    .reset_index()
    .sort_values("Year")
)

st.line_chart(
    evolucion,
    x="Year",
    y="Life expectancy"
)

# Gráfica 3: Relación entre PIB y esperanza de vida
st.write("### 3. Relación entre PIB y esperanza de vida")

datos_pib = df_filtrado[["GDP", "Life expectancy"]].dropna()

st.scatter_chart(
    datos_pib,
    x="GDP",
    y="Life expectancy"
)

# =====================================
# VALIDACIÓN ESTADÍSTICA
# =====================================

st.write("## Validación estadística")
st.write("### Comparación de esperanza de vida entre países")

# Datos para la prueba t
desarrollados = df[df["Status"] == "Developed"]["Life expectancy"].dropna()
en_desarrollo = df[df["Status"] == "Developing"]["Life expectancy"].dropna()

# Prueba t de Welch
estadistico, p_valor = ttest_ind(
    desarrollados,
    en_desarrollo,
    equal_var=False
)

# Promedios
promedio_desarrollados = desarrollados.mean()
promedio_desarrollo = en_desarrollo.mean()

col1, col2 = st.columns(2)

col1.metric(
    "Promedio países desarrollados",
    f"{promedio_desarrollados:.2f} años"
)

col2.metric(
    "Promedio países en desarrollo",
    f"{promedio_desarrollo:.2f} años"
)

st.write(f"**Valor p de la prueba estadística:** {p_valor:.6f}")

if p_valor < 0.05:
    st.success(
        "Existe una diferencia estadísticamente significativa "
        "entre los promedios de esperanza de vida de ambos grupos."
    )
else:
    st.info(
        "No se encontró una diferencia estadísticamente significativa "
        "entre los promedios de ambos grupos."
    )
desarrollados = df[df["Status"] == "Developed"]["Life expectancy"].dropna()
en_desarrollo = df[df["Status"] == "Developing"]["Life expectancy"].dropna()

# =====================================
# HALLAZGOS Y RECOMENDACIONES
# =====================================

st.write("---")
st.write("## ¿Qué nos dicen los datos?")

st.write("""
Este análisis estudia la esperanza de vida en diferentes países
del mundo y su relación con indicadores de desarrollo y economía.

### Principales hallazgos

1. La esperanza de vida promedio del conjunto de datos es de
   aproximadamente 69,22 años.

2. Los países desarrollados presentan una esperanza de vida
   promedio de 79,20 años, mientras que los países en desarrollo
   registran un promedio de 67,11 años.

3. La diferencia entre ambos grupos es de aproximadamente
   12,09 años y la prueba estadística confirma que es significativa.

4. Las gráficas permiten explorar cómo cambia la esperanza de vida
   a través de los años y cómo se relaciona con el PIB.

### ¿Qué significan estos resultados?

Los resultados muestran que existen diferencias importantes
en la esperanza de vida entre los grupos de países analizados.
Esto permite reconocer que las condiciones de desarrollo están
relacionadas con las oportunidades de tener una vida más larga.

Sin embargo, este análisis muestra asociaciones y diferencias,
no demuestra que el desarrollo económico sea la única causa
de una mayor esperanza de vida.

### Recomendaciones

- Fortalecer el acceso a los servicios de salud.
- Promover mejores condiciones de vida en los países en desarrollo.
- Continuar investigando la relación entre economía, educación
  y salud.
- Utilizar los datos como apoyo para la toma de decisiones
  en políticas públicas.
""")

# Información del proyecto
st.write("---")
st.write("### Acerca de este proyecto")

st.write("""
Este tablero interactivo fue desarrollado en Streamlit como parte
de una actividad académica de la Especialización en Ciencia de
Datos y Analítica de la Universidad Nacional Abierta y a Distancia
(UNAD).

Los datos utilizados corresponden al conjunto Life Expectancy Data
de la Organización Mundial de la Salud, obtenido de Kaggle.
""")


