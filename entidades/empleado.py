from enums.experiencia import Experiencia

class Empleado:

    def __init__(self,nombre: str, dias_trabajados: int
                 ,sueldo_diario: float, experiencia: Experiencia,):
        self.nombre = nombre
        self.dias_trabajados = dias_trabajados
        self.sueldo_diario = sueldo_diario
        self.experiencia = experiencia
        
    def calcular_sueldo_base(self) -> float:
        sueldo = (self.sueldo_diario * self.dias_trabajados)
        if self.experiencia == Experiencia.Practicante:
            sueldo_mensual = sueldo * Experiencia.Practicante.value
        elif self.experiencia == Experiencia.Junior:
            sueldo_mensual = sueldo * Experiencia.Junior.value
        elif self.experiencia == Experiencia.Intermedio:
            sueldo_mensual = sueldo * Experiencia.Intermedio.value
        elif self.experiencia == Experiencia.Senior:
            sueldo_mensual = sueldo * Experiencia.Senior.value
        elif self.experiencia == Experiencia.Experto:
            sueldo_mensual = sueldo * Experiencia.Experto.value
        elif self.experiencia == Experiencia.Jefe:
            sueldo_mensual = sueldo * Experiencia.Jefe.value    
        return sueldo_mensual