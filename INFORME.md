# 📊 Análisis de Netflix con Python

Este proyecto realiza un **análisis exploratorio de datos (EDA)** sobre el catálogo de Netflix utilizando Python, Pandas, Matplotlib y Seaborn.  
Incluye limpieza de datos, análisis de tendencias y visualizaciones claras.

---

## 1. Introducción

El objetivo de este proyecto es descubrir patrones y tendencias en el catálogo de Netflix:

- Comparar la cantidad de películas y series.  
- Analizar la evolución de lanzamientos por año.  
- Identificar los países con más contenido.  
- Explorar los géneros más populares.  

**Dataset utilizado:** `data/netflix_titles.csv` (8807 registros, 12 columnas).

---

## 2. Limpieza de datos

Se realizaron las siguientes acciones:

- Eliminación de duplicados.  
- Normalización de nombres de columnas (`minúsculas`, sin espacios).  
- Relleno de valores nulos en columnas de texto con `"Desconocido"`.  
- Conversión de fechas a formato datetime.  
- Eliminación de filas sin título.  

---

## 3. Análisis exploratorio
Los gráficos se guardarán automáticamente en la carpeta imagenes/.
### 3.1 Películas vs Series

![Películas vs Series](imagenes/tipos_contenido.png)

Se observa la proporción de contenido tipo **Películas** y **Series**.

---

### 3.2 Lanzamientos por año

![Lanzamientos por año](imagenes/lanzamientos_por_anio.png)

Se muestra la evolución de lanzamientos en Netflix a lo largo de los años.

---

### 3.3 Países con más contenido

![Top países](imagenes/paises_top.png)

Los países que producen más títulos para Netflix (Top 10).

---

### 3.4 Géneros más populares

![Top géneros](imagenes/generos_top.png)

Los géneros más frecuentes en el catálogo de Netflix (Top 10).

---

### 3.5 Distribución de duración de palículas
![Distribución de duración de películas](imagenes/duracion_peliculas.png)

Se observa la mayoría de las películas tienen una duración de entre 60 y 150 minutos

---

### 3.6 Boxplot de duración de películas

![Boxplot duración](imagenes/boxplot_duracion_tipo.png)

Comparativa de duración para identificar valores atípicos y rangos comunes.

---

## 4. Conclusiones

- La mayor parte del contenido en Netflix son **películas**.  
- Se observa un aumento significativo de lanzamientos en los últimos años.  
- Los principales países productores son [rellenar según tu análisis].  
- Los géneros más comunes son [rellenar según tu análisis].
- La mayoría de las películas duran entre 60 y 150 minutos.
- Se identifican pocos títulos extremadamente largos o cortos.


---

## 5. Autor

**Antonio Menor Flores**  
📧 [antoniomenorflores.amf@gmail.com](mailto:antoniomenorflores.amf@gmail.com)  
🔗 [LinkedIn](https://www.linkedin.com/in/antonio-menor-flores-73540332a/)

---

## 6. Cómo ejecutar el proyecto

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/AntonioMenor/netflix-analysis.git
   ```
2. Instalar dependencias:
    ```bash
    pip install -r requirements.txt
    ```

3. Ejecutar el proyecto:
    ```bash
    python main.py
   ```