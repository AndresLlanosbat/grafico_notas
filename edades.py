# Importar librerías
import numpy as np
import matplotlib.pyplot as plt

# Generar 20 edades aleatorias entre 10 y 50
edades = np.random.randint(10, 51, 20)

# Calcular promedio
promedio = np.mean(edades)

# Mostrar edades y promedio
print("Edades:", edades)
print("Promedio:", round(promedio, 2))

# Crear gráfico
plt.hist(edades, bins=5, color="lightblue", edgecolor="black")

# Línea del promedio
plt.axvline(promedio, color="red", linestyle="--", label="Promedio")

# Títulos
plt.title("Distribución de Edades")
plt.xlabel("Edades")
plt.ylabel("Cantidad de personas")

# Mostrar leyenda
plt.legend()

# Mostrar gráfico
plt.show() 