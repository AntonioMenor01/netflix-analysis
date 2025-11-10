# main.py

from src.limpieza import cargar_datos, limpiar_datos
from src.analisis import resumen_general, contar_tipos, lanzamientos_por_anio, paises_con_mas_contenido, generos_populares
from src.visualizaciones import grafico_tipos, grafico_lanzamientos_por_anio, grafico_paises, grafico_generos, distribucion_duracion, correlacion_duracion_tipo

def main():
    # 1️⃣ Cargar datos
    ruta_dataset = "data/netflix_titles.csv"
    df = cargar_datos(ruta_dataset)

    # 2️⃣ Limpiar datos
    df_limpio = limpiar_datos(df, guardar_csv=True)

    # 3️⃣ Análisis exploratorio
    print("\n--- Resumen General ---")
    resumen_general(df_limpio)

    print("\n--- Conteo de tipos ---")
    contar_tipos(df_limpio)

    print("\n--- Lanzamientos por año ---")
    lanzamientos_por_anio(df_limpio)

    print("\n--- Top países ---")
    paises_con_mas_contenido(df_limpio)

    print("\n--- Top géneros ---")
    generos_populares(df_limpio)

    # 4️⃣ Visualizaciones básicas
    grafico_tipos(df_limpio)
    grafico_lanzamientos_por_anio(df_limpio)
    grafico_paises(df_limpio)
    grafico_generos(df_limpio)

    # 5️⃣ Visualizaciones avanzadas
    distribucion_duracion(df_limpio)
    correlacion_duracion_tipo(df_limpio)

    print("\nAnálisis completo finalizado. Todos los gráficos se han guardado en 'images/'.")

if __name__ == "__main__":
    main()
