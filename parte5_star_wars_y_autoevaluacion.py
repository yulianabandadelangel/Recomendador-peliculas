# Parte 5. Películas parecidas a Star Wars y autoevaluación
# Proyecto 1: Recomendador de Películas

# ## Extra: las "gemelas" de una película concreta
# Ej.: Star Wars (1977) tiene `movieID = 50`. Buscamos sus 10 más parecidas (puede estar como A o como B en el par).

ID = 50  # Star Wars (1977)

gemelas = (similitudes
    .filter((F.col("numPares") >= MIN_USUARIOS) &
            ((F.col("movieA") == ID) | (F.col("movieB") == ID)))
    .withColumn("otra", F.when(F.col("movieA") == ID, F.col("movieB")).otherwise(F.col("movieA")))
    .join(peliculas.withColumnRenamed("movieID", "otra"), "otra")
    .select("titulo", F.round("similitud", 4).alias("similitud"), "numPares")
    .orderBy(F.col("similitud").desc())
    .limit(10))

gemelas.show(truncate=False)

# ## Autoevaluación
# - **¿Qué pasa si un usuario vio solo una película?** No puede formar ningún par con `movieA < movieB`, así que el join lo elimina. Es lo correcto, porque no aporta información para comparar películas.
# - **¿Filtré los pares A-A?** Sí, con `movieA < movieB` dentro del join (también quita los pares repetidos al revés).
# - **¿Los resultados tienen sentido?** Sí. En las películas más parecidas a Star Wars (1977), los dos primeros lugares son The Empire Strikes Back (0.9896) y Return of the Jedi (0.9857), que son de la misma saga. En tercer lugar sale Raiders of the Lost Ark, también de George Lucas.
# - **Evidencia de ejecución:** los resultados se ven debajo de cada celda.

spark.stop()
