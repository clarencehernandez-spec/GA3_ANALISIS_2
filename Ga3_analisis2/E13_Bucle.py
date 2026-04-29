#Ejercicio13
#Ejercicios del 1 al 13
#Bucles en python
#CMAHG

##Escribir un programa que muestre el eco de todo lo que el usuario introduzca hasta que el usuario escriba “salir” que terminará.


import pyfiglet

titulo = pyfiglet.figlet_format("CLarence")
print(titulo)

while True:
    frase = input("Introduce algo: ")
    if frase == "salir":
        break
    print(frase)