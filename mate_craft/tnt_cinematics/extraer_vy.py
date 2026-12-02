import pandas as pd
import numpy as np
from scipy.stats import linregress

def extraer_vy_con_pandas(ruta_archivo):
    # Leemos el archivo indicando que está separado por comas
    df = pd.read_csv(ruta_archivo)
    
    # Extraemos la columna vy
    # Podemos convertirla a una lista de Python con .tolist()
    columna_vy = df['vy'].tolist()
    
    return columna_vy

# --- Cómo usarlo ---
archivo_txt = r'shared\tnt_v0_000_000_000.csv'

try:
    vy_lista = extraer_vy_con_pandas(archivo_txt) 
    print(vy_lista)

    x=[0]
    y=[]

    for i in range(0,65):
        x.append(vy_lista[i])
        y.append(vy_lista[i])

    x.pop()

    m_np, b_np = np.polyfit(x, y, 1)

    print("--- Resultados con NumPy ---")
    print(f"Pendiente (Fricción r): {m_np:.4f}")
    print(f"Intersección (Constante c): {b_np:.4f}")

    resultado = linregress(x, y)

    print("\n--- Resultados con SciPy ---")
    print(f"Pendiente (m): {resultado.slope:.4f}")
    print(f"Intersección (b): {resultado.intercept:.4f}")
    print(f"Coeficiente de correlación (R^2): {resultado.rvalue**2:.6f}")


except FileNotFoundError:
    print(f"El archivo {archivo_txt} no fue encontrado.")