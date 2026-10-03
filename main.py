'''

Nombre: Isaac González Cazares
Proyecto: #2
Fecha: 29/09/26
Carrera: Ingeniería en Sistemas Computacionales
Grupo: B

'''

print ("Calculador de promedios de materias")
print (" ")

nom1 = (input("Escribe el nombre de la primera materia: "))
cal1 = (float(input(f"Escribe la calificación de {nom1}: ")))
print (" ")
nom2 = (input("Escribe el nombre de la segunda materia: "))
cal2 = (float(input(f"Escribe la calificación de {nom2}: ")))
print (" ")
nom3 = (input("Escribe el nombre de la tercera materia: "))
cal3 = (float(input(f"Escribe la calificación de {nom3}: ")))

calFinal = (cal1+cal2+cal3)/3

print (" ")
print ("** Resultados **")
print (" ")
print (f"La calificación de la materia de {nom1} es: {cal1}")
print (f"La calificación de la materia de {nom2} es: {cal2}")
print (f"La calificación de la materia de {nom3} es: {cal3}")
print (" ")
print (f"El promedio de las calificaciones es: {calFinal:.1f}")
