# Parte 2. Self-join y filtro movieA < movieB
# Proyecto 1: Recomendador de Películas

# ## 2. El gran cruce (Self-Join)
# Unimos la tabla **consigo misma** usando `userID`. Le ponemos dos apodos (`a` y `b`) para no confundir columnas.
# 
# Resultado: para cada usuario, todos los pares de películas que vio.
# 
# ## 3. Filtrado inteligente
# En el **mismo** join ponemos la condición `movieA < movieB`. Así:
# - se quita (A, A), que es la misma película consigo misma
# - se quita (B, A) cuando ya tenemos (A, B), que es el mismo par al revés
# 
# Esto se hace antes de agrupar, para que Spark trabaje con menos filas.

a = ratings.alias("a")
b = ratings.alias("b")

pares = (a.join(b, (F.col("a.userID") == F.col("b.userID")) &
                   (F.col("a.movieID") < F.col("b.movieID")))
          .select(F.col("a.movieID").alias("movieA"),
                  F.col("b.movieID").alias("movieB"),
                  F.col("a.rating").alias("ratingA"),
                  F.col("b.rating").alias("ratingB")))

print("Pares generados:", pares.count())
pares.show(5)
