# Matriz con el nombre del recurso y las horas trabajadas de lunes a viernes
recursos = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 5, 5, 6, 7, 8],
    ["Nancy", 8, 9, 7, 10, 9],
    ["Andres", 9, 8, 10, 9, 8]
]

# Función para calcular total de horas y clasificación
def calcular_horas(recurso):
    nombre = recurso[0]
    horas = recurso[1:]

    total_horas = sum(horas)

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return nombre, total_horas, clasificacion


# Imprimir tabla de resultados

print("-" * 48)
print("|{:^46}|".format("REPORTE SEMANAL"))
print("-" * 48)
print(f"| {'Recurso':^10} | {' Total Horas':^12} | {'Clasificación':^16} |")
print("-" * 48)

for recurso in recursos:
    nombre, total_horas, clasificacion = calcular_horas(recurso)

    print(f"| {nombre:<10} | {total_horas:<12} | {clasificacion:<16} |")

print("-" * 48)