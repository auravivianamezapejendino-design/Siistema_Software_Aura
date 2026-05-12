
from abc import ABC, abstractmethod

class Servicio(ABC):
    def __init__(self, nombre, tarifa_base):
        self.nombre = nombre
        self.tarifa_base = tarifa_base

    @abstractmethod
    def calcular_costo(self):
        """Cada servicio debe implementar su propia lógica de costos."""
        pass

    def __str__(self):
        return f"Servicio: {self.nombre} | Tarifa: ${self.tarifa_base}"

class ReservaSala(Servicio):
    def calcular_costo(self):
        return self.tarifa_base * 1.10  # Ejemplo: 10% de impuesto

class AlquilerEquipo(Servicio):
    def calcular_costo(self):
        return self.tarifa_base * 1.05  # Ejemplo: 5% de impuesto

class AsesoriaEspecializada(Servicio):
    def calcular_costo(self):
        return self.tarifa_base * 1.20  # Ejemplo: 20% de impuesto