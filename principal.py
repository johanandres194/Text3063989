import os
from hola import saludar
from despedida import despedir
from trabajando import trabajando

def limpiar():
    os.system("cls")

def menu():
    while True:
        print("1. saludar")
        print("2. despedir")
        print("3. trabajando")
        print("4. salir\n")

        opcion = int(input("Ingrese una opcion: "))
        match opcion:
            case 1:
                limpiar()
                print("Hola")
            case 2:
                limpiar()
                print("Adios")
            case 3:
                limpiar()
                trabajando()
            case 4:
                limpiar()
                print("Saliendo...")
                break
            
            case _:
                limpiar()
                print("Opcion no valida")

menu()
print("Programa terminado")
