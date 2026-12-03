# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 5: Control de horas semanales y jornada laboral por recurso
# Estudiante: Jorge Andrey Gómez Sotelo
# Grupo: 213022_1002

def pedir_horas_seguro(mensaje: str) -> float:
    """
    Pide un número de horas por teclado y valida que sea numérico y no negativo.
    """
    while True:
        try:
            val = float(input(mensaje))
            if val < 0:
                print("  [Atención]: Las horas no pueden ser un valor negativo. Intente de nuevo.")
            else:
                return val
        except ValueError:
            print("  [Atención]: Debe ingresar un número válido (ejemplo: 8 u 8.5). Intente de nuevo.")


def capturar_datos() -> list:
    """
    Registra el nombre y las horas de Lunes a Viernes para 4 trabajadores.
    """
    matriz = []
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

    print("=" * 60)
    print("      REGISTRO DE HORAS SEMANALES DEL EQUIPO DE TRABAJO")
    print("=" * 60)

    for i in range(4):
        print(f"\nRecurso #{i + 1}:")
        nombre = input("  Ingrese el nombre del trabajador: ").strip()
        while not nombre:
            print("  [Atención]: El nombre no puede quedar en blanco.")
            nombre = input("  Ingrese el nombre del trabajador: ").strip()

        trabajador = [nombre]
        for dia in dias:
            horas = pedir_horas_seguro(f"    Horas del {dia}: ")
            trabajador.append(horas)

        matriz.append(trabajador)

    return matriz


def procesar_horarios(matriz: list) -> list:
    """
    Suma las horas semanales de cada trabajador y clasifica la jornada laboral.
    """
    resultados = []
    for trabajador in matriz:
        nombre = trabajador[0]
        # Tomamos solo las horas (desde la posición 1 en adelante) y las sumamos
        total_horas = sum(trabajador[1:])

        # Regla condicional: estricto mayor a 40 para sobretiempo
        if total_horas > 40:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario estándar"

        resultados.append([nombre, total_horas, clasificacion])

    return resultados


def mostrar_reporte(resultados: list) -> None:
    """
    Muestra la tabla de resultados finales en pantalla de forma ordenada.
    """
    print("\n" + "=" * 65)
    print("   INFORME CONSOLIDADO DE JORNADA LABORAL Y HORAS TRABAJADAS")
    print("=" * 65)
    print(f"{'TRABAJADOR':<20} | {'TOTAL HORAS':<15} | {'ESTADO DE JORNADA':<20}")
    print("-" * 65)

    for res in resultados:
        nombre, total, estado = res
        print(f"{nombre:<20} | {total:<15.1f} | {estado:<20}")

    print("=" * 65)


def main():
    """
    Función principal que ejecuta el programa de principio a fin.
    """
    datos_matriz = capturar_datos()
    resultados = procesar_horarios(datos_matriz)
    mostrar_reporte(resultados)


if __name__ == "__main__":
    main()

