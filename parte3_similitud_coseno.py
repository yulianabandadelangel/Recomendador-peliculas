# Parte 3. Similitud del coseno
# Proyecto 1: Recomendador de Películas

# ## 4. Calcular la similitud del coseno
# Para cada par de películas sumamos 3 cosas:
# - **XX** = suma de (ratingA × ratingA)
# - **YY** = suma de (ratingB × ratingB)
# - **XY** = suma de (ratingA × ratingB)
# 
# Y luego:
# 
# $$\text{similitud} = \frac{XY}{\sqrt{XX} \cdot \sqrt{YY}}$$
# 
# El resultado va de 0 a 1: **más cerca de 1 = más parecidas**.
# 
# También contamos cuántos usuarios vieron las dos (`numPares`). Si solo 1 o 2 personas vieron ambas, la similitud sale 1.0 aunque no signifique nada, así que pedimos un mínimo de usuarios en común.

similitudes = (pares
    .groupBy("movieA", "movieB")
    .agg(F.sum(F.col("ratingA") * F.col("ratingA")).alias("XX"),
         F.sum(F.col("ratingB") * F.col("ratingB")).alias("YY"),
         F.sum(F.col("ratingA") * F.col("ratingB")).alias("XY"),
         F.count("*").alias("numPares"))
    .withColumn("similitud", F.col("XY") / (F.sqrt("XX") * F.sqrt("YY"))))

similitudes.show(5)
