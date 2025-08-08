import pandas as pd
import numpy as np
import os

# Cargar el archivo CSV
df = pd.read_csv('data/notas.csv')

# Estadísticas por curso
estadisticas = df.groupby('Curso')['Nota'].agg(['mean', 'max', 'min', 'std']).round(2)
print("Estadísticas por curso:")
print(estadisticas)

# Nota promedio por estudiante
promedio_estudiantes = df.groupby('Nombre')['Nota'].mean().round(2)
print("\nPromedio por estudiante:")
print(promedio_estudiantes)

# Estudiante con mejor y peor promedio
mejor = promedio_estudiantes.idxmax()
peor = promedio_estudiantes.idxmin()
print(f"\n🥇 Mejor estudiante: {mejor} ({promedio_estudiantes[mejor]})")
print(f"😓 Peor estudiante: {peor} ({promedio_estudiantes[peor]})")

# Exportar estadísticas a CSV
os.makedirs('output', exist_ok=True)
estadisticas.to_csv('output/resumen.csv')
print("\n✅ Archivo 'resumen.csv' generado en la carpeta output/")
