import random

print ("BIENVENIDO AL JUEGO DE PIEDRA, PAPEL O TIJERA") # type: ignore #Mensaje de bienvenida

#Pregunta de inicio de juego
while True:
    iniciojuego=input("¿Desea iniciar el juego?: (si/no): ").strip().lower()
    if iniciojuego in ("si","no"):
        break
    print("Ingrese una opcion valida")

if iniciojuego=="no": 
    print("Fin el juego")
    print("Hasta la próxima, GOOD BYE")

#Seleción de cantidad de rondas
else:
    while True:
        texto_ronda=input("Ingrese el número de rondas (1-10): ").strip()
        if texto_ronda.isdigit():
            ronda=int(texto_ronda)
            
            if ronda >= 1 and ronda<=10:
                print(f"Ha seleccionado:{ronda} rondas")
                break
            print("Opcion no valida, seleccione un nuero de rondas dentro del rango")
        print("Opcion no valida, seleccione un nuero de rondas dentro del rango")

    #Si la ronda esta dentro del rango pasa el siguiente bloque
    if (ronda>=1 and ronda<=10):
        #Seleccionne modalidad
        while True:
            print("Seleccione la modalidad:")
            print("1. Usuario vs PC")
            print("2. Usuario vs Usuario")
            modalidad= input("Ingrese modalidad (1 o 2): ").strip()
            if modalidad in ("1", "2"):
                break
            print("Opción no valida, seleccione una opcion válida")
            print(" ")

        #Modalidad usuario vs PC
        if modalidad=="1":
            print ("Ha seleccionado Usuario vs PC")
            print (" ")
            #Ingresa nombre de jugador
            jugador= input("Ingrese nombre de jugador: ")
            Puntos_jugador=0
            Puntos_PC=0
            Cant_empate=0
            num_ronda=1
            print (" ")

            for num_ronda in range (1,ronda + 1):
                print("***Ronda", num_ronda,"***")
                
                while True:
                    print("Ingrese una opción según el número: ")
                    print ("1. PIEDRA")
                    print ("2. PAPEL")
                    print ("3. TIJERA")
                    opcion_num=input("Ingrese una opción (1, 2, 3): ").strip()
                    if opcion_num in ("1", "2", "3"):
                        opcion_num=int(opcion_num)
                        break
                    print("Opcion no valida, seleccione una opciòn valida")

                if opcion_num == 1:
                    sel_usuario= "PIEDRA"
                    print(jugador, "ha seleccionado: ",sel_usuario)
                    
                elif opcion_num == 2:
                    sel_usuario= "PAPEL"
                    print(jugador, "ha seleccionado: ",sel_usuario)
                else:
                    sel_usuario="TIJERA"
                    print(jugador, "ha seleccionado: ",sel_usuario)
                opciones_validas=["PIEDRA", "PAPEL", "TIJERA"]
                opsPC=random.choice([1,2,3])
                if opsPC == 1:
                    PC = "PIEDRA"
                    print("PC ha seleccionado: ", opsPC)
                    
                elif opsPC==2:
                    PC = "PAPEL"
                    print("PC ha seleccionado: ", opsPC)
                else:
                    PC="TIJERA"
                    print("PC ha seleccionado: ", opsPC)

                print (" ")
                print(jugador," ha seleccionado: ",sel_usuario)
                print("La PC ha seleccionado", PC)
                    
                if sel_usuario==PC:
                    Cant_empate+=1
                    print ("EMPATE")

                elif ((sel_usuario=="PIEDRA" and PC=="TIJERA") or (sel_usuario=="PAPEL" and PC=="PIEDRA") or (sel_usuario=="TIJERA"and PC=="PAPEL")):
                    print("El ganador es: ", jugador)
                    Puntos_jugador +=1
                    
                else:
                    Puntos_PC+=1
                    print("El ganador es PC")

                print(f"Puntaje actual: {jugador}: {Puntos_jugador} / PC: {Puntos_PC} / EMPATE: {Cant_empate}")
                print(" ")

                rondas_restantes=ronda-num_ronda
                if (Puntos_jugador > Puntos_PC+rondas_restantes)or(Puntos_PC>Puntos_jugador+rondas_restantes):
                    break

            print("PUNTAJE FINAL: ")
            print(jugador, ": ", Puntos_jugador, "PC: ", Puntos_PC, "EMPATE: ",Cant_empate)

            if Puntos_jugador>Puntos_PC:
                print(" ")
                print("****EL GANADOR ES: ****",jugador)
            elif Puntos_jugador<Puntos_PC:
                print(" ")
                print("****EL GANADOR ES: PC****")
            else:
                print(" ")
                print("****EMPATE****")
                print(" ")


        elif modalidad=="2":
            print ("Ha seleccionado Usuario vs Usuario")
            print("")
            jugador_1=input("Ingrese nombre de jugador 1: ")
            jugador_2=input("Ingrese nombre de jugador 2: ")
            Puntos_jugador1=0
            Puntos_jugador2=0
            Cant_empate=0
            num_ronda=1

            for num_ronda in range (1,ronda+1):
                print("***RONDA", num_ronda,"***")

                while True:
                    print(jugador_1,"Ingrese una opcion segun el numero:")
                    print("1. PIEDRA")
                    print("2. PAPEL")
                    print("3. TIJERA")
                    op_j1 = input(f"{jugador_1}, ingrese opcion (1, 2 o 3): ").strip()
                    if op_j1 in ("1", "2", "3"):
                        op_j1 = int(op_j1)
                        break
                    print(jugador_1, "Opción no valida, seleccione una opción valida")

                if op_j1 == 1:
                    sel_jugador1 = "PIEDRA"
                elif op_j1 == 2:
                    sel_jugador1 = "PAPEL"
                else:
                    sel_jugador1 = "TIJERA"

                while True:
                    print(jugador_2, "Ingrese una opcion segun el numero:")
                    print("1. PIEDRA")
                    print("2. PAPEL")
                    print("3. TIJERA")
                    op_j2 = input(f"{jugador_2}, ingrese opcion (1, 2 o 3): ").strip()
                    if op_j2 in ("1", "2", "3"):
                        op_j2 = int(op_j2)
                        break
                    print(jugador_2, "Opción no valida, seleccione una opción valida")

                if op_j2 == 1:
                    sel_jugador2 = "PIEDRA"
                elif op_j2 == 2:
                    sel_jugador2 = "PAPEL"
                else:
                    sel_jugador2 = "TIJERA"

                print(" ")
                print(jugador_1, "ha seleccionado:", sel_jugador1)
                print(jugador_2, "ha seleccionado:", sel_jugador2)

                # Reglas de la ronda
                if sel_jugador1 == sel_jugador2:
                    Cant_empate += 1
                    print("Ganador de la ronda: EMPATE")
                elif ((sel_jugador1 == "PIEDRA" and sel_jugador2 == "TIJERA") or (sel_jugador1 == "PAPEL" and sel_jugador2 == "PIEDRA") or (sel_jugador1 == "TIJERA" and sel_jugador2 == "PAPEL")):
                    Puntos_jugador1 += 1
                    print(f"Ganador de la ronda: {jugador_1}")
                else:
                    Puntos_jugador2 += 1
                    print(f"Ganador de la ronda: {jugador_2}")

                print(f"Puntaje actual: {jugador_1}: {Puntos_jugador1} / {jugador_2}: {Puntos_jugador2} / EMPATE: {Cant_empate}")
                print(" ")

                # Evaluación de victoria anticipada al cerrar la ronda
                rondas_restantes = ronda - num_ronda
                if (Puntos_jugador1 > Puntos_jugador2 + rondas_restantes) or (Puntos_jugador2 > Puntos_jugador1 + rondas_restantes):
                    print("Victoria anticipada: ya no es posible alcanzar el puntaje.")
                    break

            print("Puntaje Final:")
            print(f"{jugador_1}: {Puntos_jugador1} / {jugador_2}: {Puntos_jugador2} / EMPATE: {Cant_empate}")

            if Puntos_jugador1 > Puntos_jugador2:
                print(" ")
                print("****EL GANADOR ES: ****", jugador_1)
            elif Puntos_jugador1 < Puntos_jugador2:
                print(" ")
                print("****EL GANADOR ES: ****", jugador_2)
            else:
                print(" ")
                print("****EMPATE****")
                print(" ")
        else:
            print("Opcion no valida, good bye")
    
    else:
        print ("Opcion no valida, seleccione un numero de rondas dentro del rango, Good bye")