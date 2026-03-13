from entidades.operador import Operador
from entidades.ingeniero import Ingeniero
from enums.experiencia import Experiencia
  
print("===========Datos del Ingeniero============")

try:

    print("Nombre: ")
    nombre = input("")

    print("Días trabajados:")
    días_trabajados = int(input())

    print("Sueldo diario: ")
    sueldo_diario = float(input())

    print("Puesto: ")
    for experiencia in Experiencia:
        print(f"{experiencia.value} - {experiencia.name}")
    print("Ingresa el nivel de experiencia del ingeniero: ")
    opcion = float(input())  
                
    print("Prestaciones: ")
    prestaciones = float(input())
        
    print("Bono por proyecto: ")
    bono_proyecto = float(input())
                
    ingeniero1 = Ingeniero(nombre, días_trabajados, sueldo_diario, Experiencia(opcion), 
                            prestaciones, bono_proyecto)
                
    sueldo_ingeniero = ingeniero1.calcular_sueldo_ingeniero()
                
    print(f"El sueldo mensual del ingeniero es : ${sueldo_ingeniero} pesos.")
    print("")
                
except ValueError:
    print("El valor de los días trabajados debe ser entero, mientras que el valor del sueldo, " 
          "prestaciones y bono por proyecto debe ser decimal.")
                
print("===========Datos del Operador============")
            
try:
    
    print("Nombre: ")
    nombre = input("")

    print("Días trabajados:")
    días_trabajados = int(input())

    print("Sueldo diario: ")
    sueldo_diario = float(input())

    print("Puesto: ")
    for experiencia in Experiencia:
        print(f"{experiencia.value} - {experiencia.name}")
    print("Ingresa el nivel de experiencia del operador: ")
    opcion = float(input())
                
    print("Bono de utilidad: ")
    bono_utilidad = float(input())
                
    operador1 = Operador(nombre, días_trabajados, sueldo_diario, Experiencia(opcion), bono_utilidad)
                
    sueldo_operador = operador1.calcular_sueldo_operador()
                
    print(f"El sueldo mensual del operador es : ${sueldo_operador} pesos.")
    print("")
                
except ValueError:
    print("El valor de los días trabajados debe ser entero, mientras que el valor del sueldo, " 
          "y bono de utilidad debe ser decimal.")