from enums.puesto import Puesto

class Empleado:

    def __init__(self,nombre: str, puesto: Puesto, dias_trabajados: int, experiencia: int ,sueldo: float):
        self.nombre = nombre
        self.puesto = puesto
        self.dias_trabajados = dias_trabajados
        self.experiencia = experiencia
        self.sueldo = sueldo