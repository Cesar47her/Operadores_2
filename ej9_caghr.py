# CAGHR
# Sistema de validacion de estudiante para examen final
# Ejercicio Final de Operadores
# Datos de estudiante ingresados por el sistema
from platform import android_ver

nombre_estudiante = 'Cesar Hernandez'
promedio = 78
matricula_pagada =True
activo = True

# Datos institucionales
estudiante_registrado = nombre_estudiante
registro_oficial = nombre_estudiante # misma referencia
alumnos_autorizados = ['Cesar Hernandez', 'Carlos Mendez','Ana Ruiz']

#Validaciones
promedio_valido = promedio >= 75
estado_valido = matricula_pagada and activo
mismo_registro = estudiante_registrado is registro_oficial
autorizado = nombre_estudiante in alumnos_autorizados

# Resultados
print(f'Promedio valido: {promedio_valido}')
print(f'Estado de cuenta y activo: {estado_valido}')
print(f'¿Es el mismo registro oficial? {mismo_registro}')
print(f'¿Esta en la lista de aurotizados? {autorizado}')

# Validacion final combinada
puede_presentar_examen = promedio_valido and estado_valido and mismo_registro and autorizado
print(f'¿Puede presentar el examen fianal? {puede_presentar_examen}')

