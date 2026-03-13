from entidades.empleado import Empleado
from enums.experiencia import Experiencia

class Operador(Empleado):
    
    def __init__(self, nombre: str, dias_trabajados: int, sueldo_diario: float, 
                 experiencia: Experiencia, bono_utilidad: float):
        super().__init__(nombre, dias_trabajados, sueldo_diario, experiencia)
        self.bono_utilidad = bono_utilidad
        
    def calcular_sueldo_operador(self) -> float:
        sueldo_base = self.calcular_sueldo_base()
        total = self.bono_utilidad + sueldo_base
        return total