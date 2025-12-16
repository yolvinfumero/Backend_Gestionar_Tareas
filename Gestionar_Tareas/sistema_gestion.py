import funciones_gestion

print("\tMENU DE OPCIONES")
print("--------------------------------------\n")

ejecucion = True

funciones_gestion.cargar_data()

while ejecucion:
    try:
        print("Elije una opcion \n")
        print("1. Agregar Tareas")
        print("2. Ver Tareas")
        print("3. Marcar completada")
        print("4. Salir\n")
        opcion = int(input("Introduce una opcion: "))
        print()

        if opcion == 1:
            print("Agrega una Tarea\n")
            funciones_gestion.gestionar_tareas()
    
        elif opcion == 2:
            funciones_gestion.ver_cronograma()
    
        elif opcion == 3:
            funciones_gestion.marcar_completada()
    
        elif opcion == 4:
            ejecucion = False
    
        else:
            print("La opcion no existe!!\n")
    except ValueError:
        print("DATO INCORRECTO!!\n")