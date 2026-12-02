# ==============================================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA | Problema 5: Control de Horas Semanales
# Estudiante: Camilo Andrés Martínez Gómez
# ==============================================================================

UMBRAL_HORAS_ESTANDAR = 40


def evaluar_jornada_recurso(registro_recurso):
    """
    Calcula el total de horas trabajadas de lunes a viernes para un recurso
    y clasifica su jornada laboral según el umbral de 40 horas.

    Parámetro:
        registro_recurso (list): Fila de la matriz con formato
            [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes].

    Retorna:
        tuple: (total_horas, clasificacion)
    """
    total_horas = 0

    # Estructura de repetición: recorre las columnas de lunes (índice 1) a viernes (índice 5)
    for horas_dia in registro_recurso[1:]:
        total_horas += horas_dia

    # Estructura de control condicional: clasifica la jornada
    if total_horas > UMBRAL_HORAS_ESTANDAR:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def mostrar_reporte_semanal(matriz_horas):
    """
    Recorre la matriz de recursos, invoca la función de evaluación
    y muestra el reporte final formateado en consola.
    """
    print("=" * 62)
    print(f"{'RECURSO':<20} | {'TOTAL HORAS':>12} | {'CLASIFICACIÓN':<20}")
    print("-" * 62)

    # Estructura de repetición: recorre cada fila (recurso) de la matriz
    for fila in matriz_horas:
        nombre = fila[0]
        total_horas, clasificacion = evaluar_jornada_recurso(fila)
        print(f"{nombre:<20} | {total_horas:>12.1f} | {clasificacion:<20}")

    print("=" * 62)


def main():
    # Matriz de 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas_equipo = [
        ["Ana Gómez", 8, 8, 8, 8, 8],          # Total: 40.0 -> Caso límite exacto
        ["Carlos Ruiz", 9, 10, 8.5, 9, 8],     # Total: 44.5 -> Sobretiempo con decimal
        ["Laura Díaz", 7, 8, 7, 8, 6],         # Total: 36.0 -> Horario estándar
        ["Mateo Torres", 10, 9, 9, 8, 7]       # Total: 43.0 -> Sobretiempo entero
    ]

    mostrar_reporte_semanal(matriz_horas_equipo)


if __name__ == "__main__":
    main()