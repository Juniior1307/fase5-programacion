# Función para calcular el nivel de compromiso
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


# Datos iniciales: matriz con al menos 5 sesiones
sesiones = [
    [101, 200, 12],   # Cliente 101
    [102, 45, 5],     # Cliente 102
    [103, 120, 6],    # Cliente 103
    [104, 250, 15],   # Cliente 104
    [105, 90, 2]      # Cliente 105
]


# Generar informe
print("=" * 50)
print("INFORME DE NIVEL DE COMPROMISO POR CLIENTE")
print("=" * 50)
print(f"{'ID Cliente':<12} | {'Clasificación':<15}")
print("-" * 50)

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]
    nivel = clasificar_compromiso(duracion, clics)
    print(f"{id_cliente:<12} | {nivel:<15}")

print("=" * 50)
