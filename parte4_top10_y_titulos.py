# Parte 4. Top 10 y títulos de las películas
# Proyecto 1: Recomendador de Películas

# ## 5. Resultado final: top 10 pares más similares
# Filtramos pares con al menos **50 usuarios en común** y ordenamos de mayor a menor similitud.

MIN_USUARIOS = 50

top10 = (similitudes
         .filter(F.col("numPares") >= MIN_USUARIOS)
         .orderBy(F.col("similitud").desc())
         .limit(10))

top10.select("movieA", "movieB", "similitud", "numPares").show()

# ## Reto: mostrar títulos en vez de números
# Hacemos join con `peliculas` **dos veces**: una para el título de A y otra para el de B.

pA = peliculas.select(F.col("movieID").alias("movieA"), F.col("titulo").alias("peliculaA"))
pB = peliculas.select(F.col("movieID").alias("movieB"), F.col("titulo").alias("peliculaB"))

top10_titulos = (top10.join(pA, "movieA").join(pB, "movieB")
                 .select("peliculaA", "peliculaB",
                         F.round("similitud", 4).alias("similitud"), "numPares")
                 .orderBy(F.col("similitud").desc()))

top10_titulos.show(truncate=False)

for fila in top10_titulos.collect():
    print(f'A quienes les gustó "{fila.peliculaA}", también les gustó "{fila.peliculaB}"  ({fila.similitud})')
