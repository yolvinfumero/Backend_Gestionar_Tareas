import json

nombre_archivo = "data.json"

#DICCIONARIO
tarea = {"id":[], "descripcion":[], "completada":[]}

#FUNCIONES

def guardar_data():
    with open(nombre_archivo, "w") as file:
        # json.dump = "vaciar" el diccionario en el archivo
        json.dump(tarea, file, indent=4)
#------------------------------------------------------------------------------------------------

def cargar_data():
    global tarea
    try:
        with open(nombre_archivo, "r") as file:
            # json.load = "llenar" el diccionario con lo que hay en el archivo
            tarea = json.load(file)
    except FileNotFoundError:
        # Si es la primera vez y el archivo no existe, no hace nada
        pass
#------------------------------------------------------------------------------------------------

def gestionar_tareas(descrip = "", num_id = 1, completada ="NO"):
    while True:
        descrip = input("Describe la Tarea: ")
        if descrip.isdigit():
            print("Introduce los datos correctamente!!\n")
        else:
            while True:
                num_id = int(input("Coloca un identificador para la tarea: "))
                verificar = num_id in tarea["id"]
                if verificar == False:
                    tarea["id"].append(num_id)
                    tarea["descripcion"].append(descrip)
                    tarea["completada"].append(completada)

                    guardar_data()

                    print("Los datos Fueron llenados exitosamente\n")
                    break
                else:
                    print("EL ID ya esta en uso\n")
        break
#------------------------------------------------------------------------------------------------

def ver_cronograma():
    print("\tVista de Cronograma")
    print("-----------------------------------\n")
    for a, b, c in zip(tarea["id"], tarea["descripcion"], tarea["completada"]):
        print(f"{a:<10} {b:<20} {c:<20}")
    print()
    print("-----------------------------------\n")
#------------------------------------------------------------------------------------------------

def marcar_completada():
    print("\tMarca como completada las Tareas")
    print("-----------------------------------\n")
    while True:
        try:
            dame_id = int(input("Dame el id por favor: "))
            verificar_id = dame_id in tarea["id"]
            if verificar_id == True:
                lista = tarea["id"]
                posicion_id = lista.index(dame_id)
                print(f"Usted ha completado la tarea: {tarea['descripcion'][posicion_id]}\n")
                listo = input("SI o NO: ")
                if listo.isdigit():
                    print("Ingresa los datos correcto!!\n")
                    continue
                else:
                    listo_mayus = listo.upper()
                    if listo_mayus == "SI":
                        tarea["completada"][posicion_id] = listo_mayus

                        guardar_data()
                        
                        print("Ha completado la tarea con Exito!!.")
                        break
                    elif listo_mayus == "NO":
                        break
                    else:
                        print("Datos in correctos!!\n")
                        continue
            else:
                print("El ID ingresado no se encuentra en el Cronograma!\n")
        except ValueError:
            print("Error!!. Ingresa datos correctos.\n")
#------------------------------------------------------------------------------------------------