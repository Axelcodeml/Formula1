import kagglehub
import os
import shutil

# 1. Descargar (como ya lo hiciste, lo tomará directo de tu caché sin volver a bajarlo)
origen = kagglehub.dataset_download("rohanrao/formula-1-world-championship-1950-2020")

# 2. Definir tu carpeta destino (usando barras normales '/' o una 'r' antes de las comillas para evitar el SyntaxError)
destino = r"C:\Users\USUARIO\Documents\GitHub\Formula1\data\raw"

# Crear la carpeta destino si por alguna razón no existe
os.makedirs(destino, exist_ok=True)

# 3. Copiar cada archivo CSV a tu carpeta raw
for archivo in os.listdir(origen):
    shutil.copy2(os.path.join(origen, archivo), destino)

# 4. Verificar que ya estén ahí
print("Archivos en tu carpeta raw:", os.listdir(destino))