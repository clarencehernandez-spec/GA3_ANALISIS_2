#Ejercicio11
#Ejercicios del 1 al 13
#Bucles en python
#CMAHG

#Escribir un programa que pida al usuario una palabra y luego muestre por pantalla una a una las letras de la
# palabra introducida empezando por la última.


import pyfiglet

titulo = pyfiglet.figlet_format("Clarence")
print(titulo)


word = input("Introduce una palabra: ")
for i in range(len(word)-1, -1, -1):
    print(word[i])