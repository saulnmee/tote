from entidades.empleado import Empleado
from enums.puesto import Puesto


class Operador(Empleado):
    
    def __init__(self, nombre, puesto, dias_trabajados, experiencia, sueldo, bono_hora):
        super().__init__(nombre, puesto, dias_trabajados, experiencia, sueldo)
        self.bono_hora = bono_hora
        

