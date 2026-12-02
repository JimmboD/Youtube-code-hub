
ruta_log = r"D:\Proyectos de programacion\Python\Escuela\Granja de mobs explicada\Datos\4Chunks.txt"
ruta_csv = r"D:\Proyectos de programacion\Python\Escuela\Granja de mobs explicada\Datos\4Chunks.csv"

with open(ruta_log, "r", encoding="utf-8") as archivo_entrada, open(ruta_csv, "w", encoding="utf-8") as archivo_salida:
    archivo_salida.write("Hora,Minuto,Segundo,Mob,X,Y,Z\n")
    
    for linea in archivo_entrada:
        # 1. Filtramos: que sea un Spawn y que no sea un phantom
        if "[Scripting][warning]-Spawn:" in linea and "phantom" not in linea:
            try:
                # Separamos el tiempo (HH:MM:SS) del resto usando el corchete '[' como ancla
                tiempo_str = linea.split("[")[0] # "17:06:52"
                h, m, s = tiempo_str.split(":")

                # Extraemos la parte después de 'minecraft:'
                # Ejemplo: "creeper,0,16,-60,10"
                datos_sucios = linea.split("minecraft:")[1].strip()
                partes = datos_sucios.split(",")

                mob = partes[0]
                # Según tus datos: 0 es dimensión, 16 es X, -60 es Y, 10 es Z
                x, y, z = partes[2], partes[3], partes[4]

                archivo_salida.write(f"{h},{m},{s},{mob},{x},{y},{z}\n")
            except IndexError:
                # Esto evita que el código truene si una línea está mal formada
                continue

print("Proceso finalizado con éxito. El CSV ya debería tener datos.")