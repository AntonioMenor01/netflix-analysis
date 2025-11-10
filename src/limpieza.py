# src/limpieza.py

import pandas as pd
import os

def cargar_datos(ruta_csv: str) -> pd.DataFrame:
    df = pd.read_csv(ruta_csv)
    print(f"Dataset cargado correctamente. {df.shape[0]} filas y {df.shape[1]} columnas.")
    return df


def limpiar_datos(df: pd.DataFrame, guardar_csv=False, ruta_guardado="data/netflix_clean.csv") -> pd.DataFrame:
    """
    Realiza limpieza básica del dataset:
    - Elimina duplicados
    - Normaliza columnas
    - Completa valores nulos
    - Convierte fechas
    - Opción de guardar versión limpia

    Retorna:
        pd.DataFrame: DataFrame limpio.
    """
    df = df.copy()

    # 1️⃣ Eliminar duplicados
    df.drop_duplicates(inplace=True)

    # 2️⃣ Normalizar nombres de columnas
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

    # 3️⃣ Completar valores nulos
    columnas_texto = ['director', 'cast', 'country', 'rating', 'duration']
    for col in columnas_texto:
        if col in df.columns:
            df.fillna({col: 'Desconocido'}, inplace=True)

    # 4️⃣ Convertir 'date_added' a datetime
    if 'date_added' in df.columns:
        df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

    # 5️⃣ Eliminar filas sin título
    df = df[df['title'].notna()]

    print(f"Limpieza completada. Dataset ahora con {df.shape[0]} filas y {df.shape[1]} columnas.")

    # 6️⃣ Guardar CSV limpio si se solicita
    if guardar_csv:
        carpeta = os.path.dirname(ruta_guardado)
        if not os.path.exists(carpeta):
            os.makedirs(carpeta)
        df.to_csv(ruta_guardado, index=False)
        print(f"Dataset limpio guardado en: {ruta_guardado}")

    return df
