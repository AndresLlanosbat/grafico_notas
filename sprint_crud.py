# ============================================
# ESTADÍSTICAS DE SPRINT - CRUD CON LOGIN
# ============================================

# Importa la librería para crear gráficos
import matplotlib .pyplot as plt

# Lista con las semanas del sprint
semanas = ["Semana 1", "Semana 2", "Semana 3", "Semana 4"]

# Lista con el porcentaje de avance
avance = [25, 50, 75, 100]

# Crea la gráfica de líneas
plt.plot(semanas, avance, marker="o", linewidth=5)

# Coloca el título del gráfico


plt.title("Avance del Sprint del Proyecto CRUD")

# Nombre del eje horizontal 
plt.xlabel("Semanas")

# Nombre del eje vertical
plt.ylabel("Porcentaje de avance")

# Recorre cada semana
for i in range(len(semanas)):

    # Muestra el porcentaje en cada punto
    plt.text(semanas[i], avance[i], f"{avance[i]}%")

# Muestra cuadrícula en el gráfico
plt.grid(True)

# Muestra la gráfica en pantalla
plt.show()