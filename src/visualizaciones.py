import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Configuración estética global
sns.set(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)


def guardar_grafico(nombre_archivo):
    """
    Guarda el gráfico actual en la carpeta /images
    Crea la carpeta si no existe
    """
    carpeta = "imagenes"
    if not os.path.exists(carpeta):
        os.makedirs(carpeta)

    ruta = os.path.join(carpeta, nombre_archivo)
    plt.tight_layout()
    plt.savefig(ruta, dpi=300)
    plt.close()
    print(f"Gráfico guardado en: {ruta}")


def grafico_tipos(df: pd.DataFrame):
    """
    Gráfico de barras: Películas vs Series
    """

    df_mapeado = df.copy()
    df_mapeado['type'] = df_mapeado['type'].map({'Movie': 'Películas', 'TV Show': 'Series'})

    conteo = df_mapeado['type'].value_counts()
    sns.barplot(x=conteo.index, y=conteo.values, color="skyblue")
    plt.title("Distribución de Películas y Series en Netflix")
    plt.xlabel("Tipo de contenido")
    plt.ylabel("Cantidad")
    guardar_grafico("tipos_contenido.png")


def grafico_lanzamientos_por_anio(df: pd.DataFrame):
    """
    Evolución anual de lanzamientos
    """
    lanzamientos = df['release_year'].value_counts().sort_index()
    sns.lineplot(x=lanzamientos.index, y=lanzamientos.values, marker="o", color="purple")
    plt.title("Evolución de lanzamientos en Netflix por año")
    plt.xlabel("Año")
    plt.ylabel("Cantidad de títulos")
    guardar_grafico("lanzamientos_por_anio.png")


def grafico_paises(df: pd.DataFrame, top_n=10):
    """
    Top países con más contenido
    """
    paises = df['country'].dropna().str.split(', ', expand=True).stack()
    top_paises = paises.value_counts().head(top_n)
    sns.barplot(y=top_paises.index, x=top_paises.values, color="salmon")
    plt.title(f"Top {top_n} países con más títulos en Netflix")
    plt.xlabel("Cantidad de títulos")
    plt.ylabel("País")
    guardar_grafico("paises_top.png")


def grafico_generos(df: pd.DataFrame, top_n=10):
    """
    Top géneros más populares
    """
    generos = df['listed_in'].dropna().str.split(', ', expand=True).stack()
    top_generos = generos.value_counts().head(top_n)
    sns.barplot(y=top_generos.index, x=top_generos.values, color="lightgreen")
    plt.title(f"Top {top_n} géneros más populares en Netflix")
    plt.xlabel("Cantidad de títulos")
    plt.ylabel("Género")
    guardar_grafico("generos_top.png")

def distribucion_duracion(df: pd.DataFrame):
    """
    Distribución de duración según tipo de contenido
    """
    # Filtrar duración numérica (para películas)
    df_peliculas = df[df['type'] == 'Movie'].copy()
    df_peliculas['duration_num'] = pd.to_numeric(df_peliculas['duration'].str.replace(' min',''), errors='coerce')

    sns.histplot(df_peliculas['duration_num'].dropna(), bins=20, color="orange", kde=True)
    plt.xlim(0, 250)  # Limitar eje X para mejor visualización
    plt.title("Distribución de duración de películas")
    plt.xlabel("Duración (minutos)")
    plt.ylabel("Cantidad")
    guardar_grafico("duracion_peliculas.png")


def correlacion_duracion_tipo(df: pd.DataFrame):
    """
    Comparación de duración por tipo de contenido (película vs serie)
    """
    # Solo películas con duración numérica
    df_peliculas = df[df['type'] == 'Movie'].copy()
    df_peliculas['duration_num'] = pd.to_numeric(df_peliculas['duration'].str.replace(' min',''), errors='coerce')

    sns.boxplot(y='duration_num', data=df_peliculas, color="skyblue")
    plt.ylim(0, 250)  # Limitar eje Y
    plt.title("Duración de películas en Netflix")
    plt.ylabel("Duración (minutos)")
    guardar_grafico("boxplot_duracion_tipo.png")

