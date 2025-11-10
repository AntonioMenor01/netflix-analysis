# src/analisis.py

import pandas as pd

def resumen_general(df: pd.DataFrame):
    """
    Muestra información general del DataFrame.
    """
    print("Resumen general del dataset:")
    print(df.info())
    print("\nPrimeras filas:")
    print(df.head())
    print("\nValores nulos por columna:")
    print(df.isnull().sum())
    print("-" * 50)


def contar_tipos(df: pd.DataFrame, ordenar=True) -> pd.DataFrame:
    """
    Cuenta cuántas películas y series hay

    Retorna:
        pd.DataFrame con columnas ['tipo', 'cantidad']
    """
    conteo = df['type'].value_counts().reset_index()
    conteo.columns = ['tipo', 'cantidad']
    if ordenar:
        conteo = conteo.sort_values('cantidad', ascending=False).reset_index(drop=True)
    print("Conteo de tipos de contenido (películas vs series):")
    print(conteo)
    print("-" * 50)
    return conteo

def lanzamientos_por_anio(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula cuántos títulos se lanzaron cada año
    """
    lanzamientos = df['release_year'].value_counts().sort_index().reset_index()
    lanzamientos.columns = ['anio', 'cantidad']
    print("Lanzamientos por año:")
    print(lanzamientos.tail(10))  # muestra los últimos años
    print("-" * 50)
    return lanzamientos


def paises_con_mas_contenido(df: pd.DataFrame, top_n=10) -> pd.DataFrame:
    """
    Muestra los países con más títulos en Netflix
    """
    # Algunos registros tienen varios países separados por coma
    paises = df['country'].dropna().str.split(', ', expand=True).stack()
    top_paises = paises.value_counts().head(top_n).reset_index()
    top_paises.columns = ['pais', 'cantidad']
    print(f"Top {top_n} países con más contenido:")
    print(top_paises)
    print("-" * 50)
    return top_paises


def generos_populares(df: pd.DataFrame, top_n=10) -> pd.DataFrame:
    """
    Analiza los géneros más frecuentes
    """
    generos = df['listed_in'].dropna().str.split(', ', expand=True).stack()
    top_generos = generos.value_counts().head(top_n).reset_index()
    top_generos.columns = ['genero', 'cantidad']
    print(f"Top {top_n} géneros más populares:")
    print(top_generos)
    print("-" * 50)
    return top_generos
