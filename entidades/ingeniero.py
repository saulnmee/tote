from entidades.empleado import Empleado
from enums.puesto import Puesto

class Ingeniero(Empleado):

    def __init__(self, nombre, puesto, dias_trabajados, experiencia, sueldo, prestaciones, bono_proyecto):
        super().__init__(nombre, puesto, dias_trabajados, experiencia, sueldo)
        self.prestaciones = prestaciones
        self.bono_proyecto = bono_proyecto  