# ============================================
# PROYECTO: DISTRIBUCIÓN DE NOTAS
# Autor: Andres
# Descripción:
# Este programa genera 30 notas aleatorias,
# calcula estadísticas y muestra un gráfico
# más organizado y fácil de entender.
# ============================================

# Importar librerías
import numpy as np
import matplotlib.pyplot as plt

# --------------------------------------------
# Generar 30 notas aleatorias entre 0 y 5
# --------------------------------------------
notas = np.random.uniform(0, 5, 30)

# --------------------------------------------
# Calcular estadísticas principales
# --------------------------------------------
media = np.mean(notas)
mediana = np.median(notas)
desviacion = np.std(notas)

# --------------------------------------------
# Mostrar resultados en consola
# --------------------------------------------
print("========== RESULTADOS ==========")
print(f"Media: {media:.2f}")
print(f"Mediana: {mediana:.2f}")
print(f"Desviación estándar: {desviacion:.2f}")

# --------------------------------------------
# Configurar tamaño de la ventana del gráfico
# --------------------------------------------
plt.figure(figsize=(10, 6))

# --------------------------------------------
# Crear histograma
# bins = cantidad de divisiones
# color = color de barras
# edgecolor = borde negro
# alpha = transparencia
# --------------------------------------------
plt.hist(
    notas,
    bins=8,
    color="skyblue",
    edgecolor="black",
    alpha=0.8
)

# --------------------------------------------
# Línea de la media
# --------------------------------------------
plt.axvline(
    media,
    color="red",
    linestyle="--",
    linewidth=2,
    label=f"Media: {media:.2f}"
)

# --------------------------------------------
# Línea de la mediana
# --------------------------------------------
plt.axvline(
    mediana,
    color="green",
    linestyle=":",
    linewidth=3,
    label=f"Mediana: {mediana:.2f}"
)

# --------------------------------------------
# Título y etiquetas
# --------------------------------------------
plt.title(
    "Distribución de Notas de Estudiantes",
    fontsize=18,
    fontweight="bold"
)

plt.xlabel(
    "Notas",
    fontsize=14
)

plt.ylabel(
    "Cantidad de estudiantes",
    fontsize=14
)

# --------------------------------------------
# Mostrar cuadrícula
# --------------------------------------------
plt.grid(
    linestyle="--",
    alpha=0.5
)

# --------------------------------------------
# Mostrar leyenda
# --------------------------------------------
plt.legend(fontsize=12)

# --------------------------------------------
# Ajustar espacios automáticamente
# --------------------------------------------
plt.tight_layout()

# --------------------------------------------
# Mostrar gráfico
# --------------------------------------------
plt.show()