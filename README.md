# 🎬 Proyecto 1: Recomendador de Películas

Sistema de recomendación con **Filtrado Colaborativo Basado en Ítems** usando PySpark y el dataset MovieLens 100k.

## Archivos
| Archivo | Qué hace | Integrante |
|---|---|---|
| `Proyecto1_Recomendador_Peliculas.ipynb` | Notebook completo con resultados | Yuliana Banda |
| `parte1_carga_datos.py` | Prepara Spark y carga `u.data` y `u.item` | (nombre) |
| `parte2_self_join.py` | Self-join por usuario y filtro `movieA < movieB` | (nombre) |
| `parte3_similitud_coseno.py` | Calcula XX, YY, XY y la similitud del coseno | (nombre) |
| `parte4_top10_y_titulos.py` | Top 10 pares y cambio de IDs por títulos | (nombre) |
| `parte5_star_wars_y_autoevaluacion.py` | Películas parecidas a Star Wars y autoevaluación | (nombre) |

## Cómo correrlo
Abrir el notebook en Google Colab y usar **Entorno de ejecución → Ejecutar todas**.

## Resultado destacado
Las películas más parecidas a *Star Wars (1977)* son *The Empire Strikes Back* (0.9896) y *Return of the Jedi* (0.9857).
