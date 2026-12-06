from abc import ABC, abstractmethod 

class IMonitoreable(ABC):
    @abstractmethod
    def a_diccionario(self):
        pass
    @abstractmethod
    def mostrar_telemetria(self):
        pass