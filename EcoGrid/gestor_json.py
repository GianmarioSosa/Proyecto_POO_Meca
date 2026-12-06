import json
from generadores import PanelSolar, Aerogenerador, MicroTurbinaHidro

def cargar_generadores(ruta_archivo="generadores.json"):
    lista_generadores = []
    try:
        with open(ruta_archivo, "r") as archivo:
            datos = json.load(archivo)

        for elemento in datos:
            tipo = elemento["tipo"]
            if tipo == "PanelSolar":
                generador = PanelSolar(
                    elemento["codigo"],
                    elemento["capacidad_max_kwh"],
                    elemento["angulo_inclinacion"],
                    elemento["salud"],
                    elemento["encendido"]
                )
                lista_generadores.append(generador)
            elif tipo == "Aerogenerador":
                generador = Aerogenerador(
                    elemento["codigo"],
                    elemento["capacidad_max_kwh"],
                    elemento["longitud_aspas"],
                    elemento["salud"],
                    elemento["encendido"]
                )
                lista_generadores.append(generador)
            elif tipo == "MicroTurbinaHidro":
                generador = MicroTurbinaHidro(
                    elemento["codigo"],
                    elemento["capacidad_max_kwh"],
                    elemento["caudal_nominal"],
                    elemento["salud"],
                    elemento["encendido"]
                )
                lista_generadores.append(generador)
            else:
                print(f"Aviso: Tipo de generador no reconocido ({tipo}).")

    except FileNotFoundError:
        print("No se encontró el archivo generadores.json. Se inicia con una lista vacía.")
    except json.JSONDecodeError:
        print("Error: El archivo generadores.json está corrupto. Se inicia con una lista vacía.")
        return []

    return lista_generadores


def guardar_generadores(lista_generadores, ruta_archivo="generadores.json"):
    datos_guardar = []
    for generador in lista_generadores:
        datos_guardar.append(generador.a_diccionario())

    with open(ruta_archivo, "w") as archivo:
        json.dump(datos_guardar, archivo, indent=4)
    print("Datos guardados en generadores.json.")