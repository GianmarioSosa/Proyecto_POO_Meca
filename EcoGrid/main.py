import random
from generadores import PanelSolar, Aerogenerador, MicroTurbinaHidro
from gestor_json import cargar_generadores, guardar_generadores
from base_datos import Sector

def mostrar_menu():

    print("ECOGRID-UCAB - MENU PRINCIPAL")
    print("1. Ver telemetria de generadores")
    print("2. Instalar nuevo generador")
    print("3. Realizar mantenimiento")
    print("4. Simular jornada climatica")
    print("5. Gestion de sectores conectados")
    print("6. Reporte de balance energetico")
    print("7. Guardar cambios y salir")

def mostrar_submenu_sectores():
    print("\n GESTION DE SECTORES")
    print("1. Agregar nuevo sector")
    print("2. Listar todos los sectores")
    print("3. Filtrar sectores por prioridad")
    print("4. Actualizar sector por ID")
    print("5. Eliminar sector por ID")
    print("6. Volver al menu principal")


def buscar_generador_por_codigo(generadores, codigo):
    for equipo in generadores:
        if equipo.get_codigo() == codigo:
            return equipo
    return None

def ver_telemetria(generadores):
    print("\nTELEMETRIA DE GENERADORES")
    if len(generadores) == 0:
        print("No hay generadores registrados en memoria.")
        return

    for equipo in generadores:
        equipo.mostrar_telemetria()

def instalar_generador(generadores):
    print("\n INSTALAR NUEVO GENERADOR")
    print("1. Panel Solar")
    print("2. Aerogenerador")
    print("3. Micro Turbina Hidro")

    try:
        tipo_opcion = int(input("Seleccione el tipo de generador (1-3): "))
        codigo = input("Ingrese el codigo del equipo (ej. SOL-02): ")
        capacidad = float(input("Ingrese la capacidad maxima (kWh): "))
        salud_texto = input("Ingrese la salud inicial (0-100, por defecto 100): ")
        if salud_texto == "":
            salud = 100.0
        else:
            salud = float(salud_texto)

        if tipo_opcion == 1:
            angulo = float(input("Ingrese el angulo de inclinacion (0-90 grados): "))
            nuevo_equipo = PanelSolar(codigo, capacidad, angulo, salud, True)
        elif tipo_opcion == 2:
            longitud = float(input("Ingrese la longitud de las aspas (metros): "))
            nuevo_equipo = Aerogenerador(codigo, capacidad, longitud, salud, True)
        elif tipo_opcion == 3:
            caudal = float(input("Ingrese el caudal nominal (L/s): "))
            nuevo_equipo = MicroTurbinaHidro(codigo, capacidad, caudal, salud, True)
        else:
            print("Opcion de tipo no valida.")
            return

        if buscar_generador_por_codigo(generadores, codigo) is not None:
            print(f"Error: Ya existe un generador con el codigo '{codigo}'.")
            return

        generadores.append(nuevo_equipo)
        print(f"Generador '{nuevo_equipo.get_codigo()}' agregado correctamente.")
    except ValueError as error:
        print(f"Error en los datos ingresados: {error}")

def realizar_mantenimiento(generadores):
    print("\n REALIZAR MANTENIMIENTO")
    if len(generadores) == 0:
        print("No hay generadores registrados para mantener.")
        return

    codigo = input("Ingrese el codigo del generador: ")
    equipo = buscar_generador_por_codigo(generadores, codigo)

    if equipo is None:
        print(f"No se encontro ningun generador con el codigo '{codigo}'.")
        return

    print("1. Mantenimiento preventivo (+25% salud)")
    print("2. Mantenimiento correctivo personalizado")

    try:
        tipo_mant = int(input("Seleccione el tipo de mantenimiento (1 o 2): "))
        if tipo_mant == 1:
            equipo.realizar_mantenimiento()
        elif tipo_mant == 2:
            puntos = float(input("Ingrese los puntos de recuperacion de salud: "))
            equipo.realizar_mantenimiento(puntos)
        else:
            print("Opcion no valida.")
    except ValueError as error:
        print(f"Error al realizar mantenimiento: {error}")


def simular_jornada(generadores):
    print("\n SIMULAR JORNADA CLIMATICA")
    if len(generadores) == 0:
        print("No hay generadores para simular.")
        return

    print("Elija el clima:")
    print("1.soleado")
    print("2.ventoso")
    print("3.lluvioso")
    print("4.nublado")
    print("5.aleatorio")

    try:
        opcion_clima = int(input("Seleccione una opcion (1-5): "))
        if opcion_clima == 1:
            clima = "soleado"
        elif opcion_clima == 2:
            clima = "ventoso"
        elif opcion_clima == 3:
            clima = "lluvioso"
        elif opcion_clima == 4:
            clima = "nublado"
        elif opcion_clima == 5:
            climas = ["soleado", "ventoso", "lluvioso", "nublado"]
            clima = random.choice(climas)
        else:
            print("Opcion de clima no valida.")
            return None

        print(f"\nClima de la jornada: {clima}")
        total_generado = 0.0

        for equipo in generadores:
            energia = equipo.generar_energia(clima)
            total_generado = total_generado + energia
            print(f"Equipo {equipo.get_codigo()} produjo: {energia:.2f} kWh")

        print(f"\nEnergia total generada en la jornada: {total_generado:.2f} kWh")
        return total_generado
    except ValueError as error:
        print(f"Error en la simulacion: {error}")
        return None


def gestionar_sectores():
    while True:
        mostrar_submenu_sectores()
        try:
            opcion = int(input("Seleccione una opcion (1-6): "))
        except ValueError:
            print("Error: Debe ingresar un numero valido.")
            continue

        if opcion == 1:
            try:
                nombre = input("Ingrese el nombre del sector: ")
                demanda = float(input("Ingrese la demanda en kWh: "))
                prioridad = input("Ingrese la prioridad (Alta, Media o Baja): ")
                nuevo_sector = Sector(nombre, demanda, prioridad)
                nuevo_sector.guardar()
            except ValueError as error:
                print(f"Error al registrar sector: {error}")

        elif opcion == 2:
            sectores = Sector.listar_todos()
            print("\n TODOS LOS SECTORES")
            if len(sectores) == 0:
                print("No hay sectores registrados.")
            else:
                for sec in sectores:
                    print(f"ID: {sec.id}. Nombre: {sec.nombre}. Demanda: {sec.demanda_kwh} kWh. Prioridad: {sec.prioridad}")

        elif opcion == 3:
            prioridad = input("Ingrese la prioridad a filtrar (Alta, Media o Baja): ")
            if prioridad != "Alta" and prioridad != "Media" and prioridad != "Baja":
                print("Prioridad no valida. Use Alta, Media o Baja.")
                continue

            sectores = Sector.listar_todos(prioridad)
            print(f"\n--- SECTORES CON PRIORIDAD '{prioridad}' ---")
            if len(sectores) == 0:
                print("No hay sectores con esa prioridad.")
            else:
                for sec in sectores:
                    print(f"ID: {sec.id}. Nombre: {sec.nombre}. Demanda: {sec.demanda_kwh} kWh. Prioridad: {sec.prioridad}")

        elif opcion == 4:
            try:
                id_buscar = int(input("Ingrese el ID del sector a actualizar: "))
                sectores = Sector.listar_todos()
                sector_encontrado = None
                for sec in sectores:
                    if sec.id == id_buscar:
                        sector_encontrado = sec
                        break

                if sector_encontrado is None:
                    print(f"No existe un sector con ID {id_buscar}.")
                    continue

                print("Desea cambiar la demanda? (s/n): ")
                resp_dem = input().upper()
                nueva_demanda = None
                if resp_dem == "S":
                    nueva_demanda = float(input("Nueva demanda en kWh: "))

                print("Desea cambiar la prioridad? (s/n): ")
                resp_prio = input().upper()
                nueva_prioridad = None
                if resp_prio == "S":
                    nueva_prioridad = input("Nueva prioridad (Alta, Media o Baja): ")

                sector_encontrado.actualizar(nueva_demanda, nueva_prioridad)
            except ValueError as error:
                print(f"Error al actualizar sector: {error}")

        elif opcion == 5:
            try:
                id_eliminar = int(input("Ingrese el ID del sector a eliminar: "))
                sectores = Sector.listar_todos()
                sector_encontrado = None
                for sec in sectores:
                    if sec.id == id_eliminar:
                        sector_encontrado = sec
                        break

                if sector_encontrado is None:
                    print(f"No existe un sector con ID {id_eliminar}.")
                else:
                    sector_encontrado.eliminar()
            except ValueError:
                print("Error: Debe ingresar un ID numerico valido.")

        elif opcion == 6:
            break

        else:
            print("Opcion no valida. Intente de nuevo.")


def reportar_balance(generadores, ultima_generacion):
    print("\n REPORTE DE BALANCE ENERGETICO")
    if ultima_generacion is None:
        print("No hay una jornada simulada aun. Debe simular una jornada primero.")
        generacion_total = simular_jornada(generadores)
        if generacion_total is None:
            print("No se pudo generar el reporte de balance energetico.")
            return
    else:
        generacion_total = ultima_generacion

    demanda_total = Sector.obtener_demanda_total()
    diferencia = generacion_total - demanda_total

    print(f"Generacion total: {generacion_total:.2f} kWh")
    print(f"Demanda total de sectores: {demanda_total:.2f} kWh")

    if diferencia > 0:
        print(f"Diagnostico: SUPERAVIT (+{diferencia:.2f} kWh).")
    elif diferencia == 0:
        print("Diagnostico: EQUILIBRIO (0.00 kWh).")
    else:
        print(f"Diagnostico: DEFICIT ({diferencia:.2f} kWh).")
        print("Sugerencia: Realice mantenimiento a los generadores o desconecte sectores de prioridad Baja.")


if __name__ == "__main__":
    Sector.inicializar_tabla()
    generadores = cargar_generadores()
    ultima_generacion = None

    while True:
        mostrar_menu()
        try:
            opcion = int(input("Seleccione una opcion (1-7): "))
        except ValueError:
            print("Error: Por favor ingrese un numero valido.")
            continue

        if opcion == 1:
            ver_telemetria(generadores)
        elif opcion == 2:
            instalar_generador(generadores)
        elif opcion == 3:
            realizar_mantenimiento(generadores)
        elif opcion == 4:
            resultado_jornada = simular_jornada(generadores)
            if resultado_jornada is not None:
                ultima_generacion = resultado_jornada
        elif opcion == 5:
            gestionar_sectores()
        elif opcion == 6:
            reportar_balance(generadores, ultima_generacion)
        elif opcion == 7:
            guardar_generadores(generadores)
            print("Saliendo del sistema EcoGrid-UCAB. Hasta luego.")
            break
        else:
            print("Opcion no valida. Elija entre 1 y 7.")