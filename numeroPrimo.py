
 # Escribe un programa que se encargue de comprobar si un número es o no primo.
 # Hecho esto, imprime los números primos entre 1 y 100.
 

def numPrimo(num)->bool:
    numPrimo=True
    for i in range(2, num):
        if num%i==0:
            numPrimo=False
            break
    return numPrimo

def printNumPrimo():
    for i in range(1,101):
        if numPrimo(i):
            print(i)

