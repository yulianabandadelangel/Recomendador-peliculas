# Parte 1. Preparar Spark y cargar los datos
# Proyecto 1: Recomendador de Películas

# ## 0. Preparar Spark y descargar los datos

!pip install -q pyspark
!wget -q "https://raw.githubusercontent.com/josepgarcia/datos/main/ml-100k.zip" -P ./DATOS
!unzip -o -q ./DATOS/ml-100k.zip -d ./DATOS
!ls ./DATOS/ml-100k | head

from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.types import StructType, StructField, IntegerType, LongType

spark = SparkSession.builder.appName("RecomendadorPeliculas").getOrCreate()
spark

# ## 1. Carga y preparación
# `u.data` está separado por **tabulador** y no trae encabezados, así que le decimos qué columnas tiene. Al final nos quedamos solo con `userID, movieID, rating`.

esquema = StructType([
    StructField("userID", IntegerType()),
    StructField("movieID", IntegerType()),
    StructField("rating", IntegerType()),
    StructField("timestamp", LongType()),
])

ratings = (spark.read.csv("./DATOS/ml-100k/u.data", sep="\t", schema=esquema)
           .select("userID", "movieID", "rating"))

print("Total de calificaciones:", ratings.count())
ratings.show(5)

# Ahora `u.item` (los títulos). Está separado por `|` y tiene caracteres latinos, por eso usamos `encoding=ISO-8859-1`. Solo necesitamos las 2 primeras columnas.

peliculas = (spark.read.csv("./DATOS/ml-100k/u.item", sep="|", encoding="ISO-8859-1")
             .select(F.col("_c0").cast("int").alias("movieID"),
                     F.col("_c1").alias("titulo")))
peliculas.show(5, truncate=False)
