# Importar librerías
import numpy as np
import matplotlib.pyplot as plt

# Generar 15 temperaturas aleatorias
temperaturas = np.random.randint(18, 35, 15)

# Calcular temperatura promedio
promedio = np.mean(temperaturas)

# Mostrar datos
print("Temperaturas:", temperaturas)
print("Promedio:", round(promedio, 2))

# Crear gráfico
plt.plot(temperaturas, marker="o", linestyle="-")

# Línea del promedio
plt.axhline(promedio, color="red", linestyle="--", label="Promedio")

# Títulos
plt.title("Temperaturas del Día")
plt.xlabel("Horas")
plt.ylabel("Temperatura")

# Mostrar leyenda
plt.legend()

# Mostrar gráfico
plt.show()