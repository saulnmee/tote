from entidades.empleado import Empleado
from enums.experiencia import Experiencia

class Ingeniero(Empleado):

    def __init__(self, nombre: str, dias_trabajados: int, sueldo_diario: float, experiencia: Experiencia,
                 prestaciones: float, bono_proyecto: float):
        super().__init__(nombre, dias_trabajados, sueldo_diario, experiencia)
        self.prestaciones = prestaciones
        self.bono_proyecto = bono_proyecto  
        
    def calcular_sueldo_ingeniero(self) -> float:
        sueldo_base = self.calcular_sueldo_base()
        total = (self.prestaciones * self.bono_proyecto) + sueldo_base
        return total