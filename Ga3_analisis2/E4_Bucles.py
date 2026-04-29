#Ejercicio4
#Ejercicios del 1 al 13
#Bucles en python
#CMAHG
#Escribir un programa que pida al usuario un número entero positivo y muestre por pantalla la cuenta
# atrás desde ese número hasta cero separados por comas.

n = int(input("Introduce un número entero positivo: "))
for i in range(n, -1, -1):
    print(i, end=", ")
