#1. ENTRADA DE DATOS
print("--CALCULADORA DE MATRICULA--")
carrera = input("Ingrese el programa de ERstudios:")
# Convertimos el costo a decimal con float()
costo_base = float(input("Ingrese el costo base de la matricula 8s/): "))
#2. PROCESO (el rectangulo en DFD)
#Calculamos un recargo administrativo del 5%
recargo = costo_base * 0.05
# Calculamos el total
total_pagar = costo_base + recargo

#3. SALIDA DE DATOS
# Las f-strings (F) permiten inyectar variables en el texto usando llaves[]
print("/n---RECIBO DE PAGO---")
print(f"Carrera: [carrera]")
print(f"Costo Base: s/ [costo_base]")
print(f"Recargo (5%):S/recargo]")
print(f"TOTAL A PAGAR: S/ {total_pagar}")





print("SISTEMA DE SEGURIDAD") 
edad = int(input("Ingrese su edad:"))

#Evaluamos la condicion
if edad >= 18:
    # Este bloqu se ejecuta si la condicion es VERDADERA
    print("Acceso permitido al sistema.")
    print("Bienvenido.")
else:
    #Este bloque se ejecuta si la condicion es FALSA
    print("Accesodenegado.")
    print("Debe ser mayor de edad para ingresar.")

# Esta linea esta fuera del if/else porque no tiene sangría. Se ejecuta siempre.
print("Cerrado validador...")



print("---EVALUACION DE RENDIMIENTO ACADEMICO---")
nota = float(input("Ingrese el promedio final (0-20):"))
# Usamos 'and' para asegurarnos de que la nota este en un rango valido
if nota >= 0 and nota <= 20:
    if nota >= 18:
        print("Rendimiento: EXCELENTE. ¡Felicitaciones!")
    elif nota >= 13:
        print("Rendimiento: APROBADO. Buen trabajo.")
    elif nota >= 10:
        print("Rendimiento: EN RIESGO. Requiere nivelacion.")
    else:
        print("Rendimiento: DEFICIENTE. Repite la unidad.")
else:
    # Si ingresa una nota como 25 o -3, cae aqui
    print("ERROR: La nota ingresada no es valida. Debe ser entre 0 y 20.")

