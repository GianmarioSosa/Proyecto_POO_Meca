from interfaces import IMonitoreable
from abc import ABC, abstractmethod

class GeneradorEnergia(IMonitoreable, ABC):
    def __init__(self, codigo, capacidad_max_kwh, salud=100, encendido=True):
        self.set_codigo(codigo)
        self.set_capacidad_max_kwh(capacidad_max_kwh)
        self.set_salud(salud)
        self.set_encendido(encendido)

    @abstractmethod
    def generar_energia(self, clima):
        pass

    @abstractmethod
    def calcular_costo_mantenimiento(self):
        pass

    # Getters y Setters
    def get_codigo(self):
        return self.__codigo

    def set_codigo(self, codigo):
        if codigo == "":
            raise ValueError("El código no puede estar vacío (ejemplo: SOL-01).")
        self.__codigo = codigo

    def get_capacidad_max_kwh(self):
        return self.__capacidad_max_kwh

    def set_capacidad_max_kwh(self, capacidad_max_kwh):
        if capacidad_max_kwh <= 0:
            raise ValueError("La capacidad máxima tiene que ser mayor a 0.")
        self.__capacidad_max_kwh = capacidad_max_kwh

    def get_salud(self):
        return self.__salud

    def set_salud(self, salud):
        if salud > 100:
            self.__salud = 100
        elif salud < 0:
            self.__salud = 0
        else:
            self.__salud = salud

    def get_encendido(self):
        return self.__encendido

    def set_encendido(self, encendido):
        self.__encendido = encendido

    def mostrar_telemetria(self):
        if self.get_encendido():
            estado = "Encendido"
        else:
            estado = "Apagado"
        print(f"Código: {self.get_codigo()}. Capacidad  Maxima: {self.get_capacidad_max_kwh()} kWh. Salud: {self.get_salud()}% | Estado: {estado}")

    def realizar_mantenimiento(self, puntos_recuperacion=None):
        if puntos_recuperacion is None:
            puntos = 25
        else:
            if puntos_recuperacion < 0:
                raise ValueError("Los puntos de recuperación no pueden ser negativos.")
            puntos = puntos_recuperacion

        costo = self.calcular_costo_mantenimiento()
        self.set_salud(self.get_salud() + puntos)
        print(f"Mantenimiento listo en {self.get_codigo()} (+{puntos}%). Salud actual: {self.get_salud()}%. Costo: ${costo}")


class PanelSolar(GeneradorEnergia):
    def __init__(self, codigo, capacidad_max_kwh, angulo_inclinacion=15.0, salud=100, encendido=True):
        super().__init__(codigo, capacidad_max_kwh, salud, encendido)
        self.set_angulo_inclinacion(angulo_inclinacion)

    def get_angulo_inclinacion(self):
        return self.__angulo_inclinacion

    def set_angulo_inclinacion(self, angulo_inclinacion):
        if angulo_inclinacion < 0 or angulo_inclinacion > 90:
            raise ValueError("El ángulo tiene que estar entre 0 y 90 grados.")
        self.__angulo_inclinacion = angulo_inclinacion

    def generar_energia(self, clima):
        if not self.get_encendido() or self.get_salud() <= 15:
            print(f"Alerta: {self.get_codigo()} está apagado o con salud menor o igual a 15%, Necesita mantenimiento.")
            return 0.0

        if clima == "soleado":
            factor = 1.0
        elif clima == "nublado" or clima == "ventoso":
            factor = 0.5
        elif clima == "lluvioso":
            factor = 0.2
        else:
            raise ValueError("Clima no válido (use soleado, ventoso, lluvioso o nublado).")

        energia = self.get_capacidad_max_kwh() * factor * (self.get_salud() / 100)
        self.set_salud(self.get_salud() - 5)
        return energia

    def calcular_costo_mantenimiento(self):
        desgaste = 100 - self.get_salud()
        return 15 + (desgaste * 0.5)

    def a_diccionario(self):
        return {
            "tipo": "Panel Solar",
            "codigo": self.get_codigo(),
            "capacidad_max_kwh": self.get_capacidad_max_kwh(),
            "salud": self.get_salud(),
            "encendido": self.get_encendido(),
            "angulo_inclinacion": self.get_angulo_inclinacion()
        }

    def mostrar_telemetria(self):
        super().mostrar_telemetria()
        print(f"Tipo: Panel Solar. Ángulo de inclinación: {self.get_angulo_inclinacion()}°")


class Aerogenerador(GeneradorEnergia):
    def __init__(self, codigo, capacidad_max_kwh, longitud_aspas, salud=100, encendido=True):
        super().__init__(codigo, capacidad_max_kwh, salud, encendido)
        self.set_longitud_aspas(longitud_aspas)

    def get_longitud_aspas(self):
        return self.__longitud_aspas

    def set_longitud_aspas(self, longitud_aspas):
        if longitud_aspas <= 0:
            raise ValueError("La longitud de las aspas tiene que ser mayor a 0.")
        self.__longitud_aspas = longitud_aspas

    def generar_energia(self, clima):
        if not self.get_encendido() or self.get_salud() <= 15:
            print(f"Alerta: {self.get_codigo()} está apagado o con salud menor o igual 15%. Necesita mantenimiento.")
            return 0.0

        if clima == "ventoso":
            factor = 1.0
        elif clima == "lluvioso":
            factor = 0.7
        elif clima == "soleado" or clima == "nublado":
            factor = 0.3
        else:
            raise ValueError("Clima no válido (use soleado, ventoso, lluvioso o nublado).")

        energia = self.get_capacidad_max_kwh() * factor * (self.get_salud() / 100)
        self.set_salud(self.get_salud() - 8)
        return energia

    def calcular_costo_mantenimiento(self):
        desgaste = 100 - self.get_salud()
        return 40 + (desgaste * 1.2)

    def a_diccionario(self):
        return {
            "tipo": "Aerogenerador",
            "codigo": self.get_codigo(),
            "capacidad_max_kwh": self.get_capacidad_max_kwh(),
            "salud": self.get_salud(),
            "encendido": self.get_encendido(),
            "longitud_aspas": self.get_longitud_aspas()
        }

    def mostrar_telemetria(self):
        super().mostrar_telemetria()
        print(f"Tipo: Aerogenerador. Longitud de aspas: {self.get_longitud_aspas()} m")


class MicroTurbinaHidro(GeneradorEnergia):
    def __init__(self, codigo, capacidad_max_kwh, caudal_nominal, salud=100, encendido=True):
        super().__init__(codigo, capacidad_max_kwh, salud, encendido)
        self.set_caudal_nominal(caudal_nominal)

    def get_caudal_nominal(self):
        return self.__caudal_nominal

    def set_caudal_nominal(self, caudal_nominal):
        if caudal_nominal <= 0:
            raise ValueError("El caudal nominal tiene que ser mayor a 0.")
        self.__caudal_nominal = caudal_nominal

    def generar_energia(self, clima):
        if not self.get_encendido() or self.get_salud() <= 15:
            print(f"Alerta: {self.get_codigo()} está apagado o con salud menor o igual 15%. Necesita mantenimiento.")
            return 0.0

        if clima == "lluvioso":
            factor = 1.0
        elif clima == "soleado" or clima == "ventoso" or clima == "nublado":
            factor = 0.65
        else:
            raise ValueError("Clima no válido (use soleado, ventoso, lluvioso o nublado).")

        energia = self.get_capacidad_max_kwh() * factor * (self.get_salud() / 100)
        self.set_salud(self.get_salud() - 6)
        return energia

    def calcular_costo_mantenimiento(self):
        desgaste = 100 - self.get_salud()
        return 30 + (desgaste * 0.8)

    def a_diccionario(self):
        return {
            "tipo": "Micro Turbina Hidro",
            "codigo": self.get_codigo(),
            "capacidad_max_kwh": self.get_capacidad_max_kwh(),
            "salud": self.get_salud(),
            "encendido": self.get_encendido(),
            "caudal_nominal": self.get_caudal_nominal()
        }

    def mostrar_telemetria(self):
        super().mostrar_telemetria()
        print(f"Tipo: Micro Turbina Hidro. Caudal nominal: {self.get_caudal_nominal()} L/s")