import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

df=pd.read_csv(r"D:\Proyectos de programacion\Python\Escuela\Granja de mobs explicada\Datos\4Chunks.csv")

coordenadas_X=df["X"]
coordenadas_Z=df["Z"]

fig, ax=plt.subplots(figsize=(6,6))

ax.scatter(coordenadas_X, coordenadas_Z,c="Yellow",marker="o")
ax.xaxis.set_major_locator(MultipleLocator(4))
ax.yaxis.set_major_locator(MultipleLocator(4))
ax.grid(True,linestyle="--", alpha=0.5)

plt.show()