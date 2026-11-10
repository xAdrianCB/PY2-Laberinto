import tkinter as tk



#E: nombre
#S: retorna una matriz 
#R: entrada nombre debe ser tipo string
def cargar_archivo(nombre):
    if isinstance(nombre,str):
        lista = []
        with open(nombre,"r") as archivo:
            lineas = archivo.readlines()
            for i in lineas:
                lista+= [i.strip().split(";")]
            return lista
    else:
        print("Error: nombre debe ser tipo string")
#E: nivel
#S: retorna una matriz 
#R: entrada nivel debe ser tipo string
def cargar_mapa(nivel):
    if isinstance(nivel,str):
        lista = []
        sim = ["#",".","J","S","*",">","<","^","v","O",
               "A","B","C","D","E","F","G","H","I",
               "1","2","3","4","5","6","7","8","9"]
        with open(nivel,"r") as archivo:
            lineas = archivo.readlines()
            dato = lineas[0].strip().split(";")
            dato = int(dato[1])
            if not isinstance (dato,int):
                return "Error: limite de movimiento debe ser un numeroe entero"

            indice = 0
            for linea in lineas:
                if indice != 0:
                    temp=[]
                    for n in linea.strip():
                        for i in sim:
                            if n == i:
                                temp+= [n]
                    lista+= [temp]
                indice += 1
            if len(lista) != len(lista[0]):
                if validar_rectangular(lista):
                    if encontrar_puerta(lista):
                        if bordeCompleto(lista):
                            if validar_jugadorsalida(lista):
                                if validar_objeto(lista):
                                    return lista
    else:
        print("Error: nombre debe ser tipo string")

#E: nombre
#S: retorna el limite de movimientos del nivel
#R: entrada nombre debe ser tipo string
def obtenerMovimiento(nombre):
    if isinstance(nombre, str):
        with open(nombre,"r") as archivo:
            lineas = archivo.readlines()
            dato = lineas[0].strip().split(";")
            dato = [dato[1]]
            return dato
#E: matriz
#S: valor booleano, True si cumple con tener la misma cantidad de columnas, False sino
#R: matriz debe ser tipo lista
def validar_rectangular(matriz):
    if isinstance(matriz,list):
        for i in matriz:
            if len(i) != len(matriz[0]):
                return False
        return True
    else:
        return "Error: entradaba debe ser tipo lista"

#E: matriz
#S: valor booleano, True si todos los bordes corresponde a # y false sino
#R: n/a
def bordeCompleto(matriz):
    for fil in range(len(matriz)):
        for col in range(len(matriz[0])):
            if fil == 0 or fil == len(matriz)-1:
                if matriz[fil][col] != "#":
                    return False
            if col == 0 or col == len(matriz[0])-1:
                if matriz[fil][col] != "#":
                    return False
    return True

#E: matriz
#S: retorna valores booleano, true si no se repite "J" o "S" y false si se repite
#R: n/a
def validar_jugadorsalida(matriz):
    salida = []
    jugador = []
    for fila in matriz:
        for elem in fila:
            if elem == "S":
                salida+= elem
            if elem == "J":
                jugador+= elem
    if len(jugador)!=1:
        return False
    if len(salida)!= 1:
        return False
    return True

#E: matriz
#S: retorna True si encuentra al menos un objeto ("*") o false si no encuntra ninguno
#R: n/a
def validar_objeto(matriz):
    for fila in matriz:
        for elem in fila:
            if elem == "*":
                return True
    return False

#E: matriz
#S: valor booleano, True si todos los candados tiene su llave correspondiente y no se repiten las llaves
#R: n/a
def encontrar_puerta(matriz):
    puerta1 = ["A","B","C","D","E","F","G","H","I"]
    llaves1 = ["1","2","3","4","5","6","7","8","9"]
    res1 = []
    res2 = []
    for fila in matriz:
        for elem in fila:
            for n in puerta1:
                if elem == n:
                    res1+= [elem]
            for n in llaves1:
                if elem == n:
                    res2+= [elem]

    for i in range(len(res2)): #no rpetidos
        for n in range(i+1, len(res2)):
            if res2[i] == res2[n]:
                return False
    for i in range(len(llaves1)): #cada llave pa su candado brrr
        if llaves1[i] in res2 and puerta1[i] not in res1:
            return False
    return True

#E: tecla,M,cor
#S: retorna valores booleanos, False si topa con pared, True sino
#R: n/a
def detectar_movimiento(tecla,M,cor):
    """
    m es la matriz, cor de col y fila, tecla direccion
    """
    if tecla == "w":
        if M[cor[0]-1][cor[1]] != "#":
            return True
        else:
            return False
    elif tecla == "s":
        if M[cor[0]+1][cor[1]] != "#":
            return True
        else:
            return False
    elif tecla == "d":
            if M[cor[0]][cor[1]+1] != "#":
                return True
            else:
                return False
    elif tecla == "a":
            if M[cor[0]][cor[1]-1] != "#":
                return True
            else:
                return False

#E: matriz
#S: n/a, redibuja la interfaz grafica
#R: n/a
def actualizar_interfaz(matriz):

    for fil in range(len(matriz)):
        for col in range(len(matriz[fil])):
            elemento = matriz[fil][col]
            if elemento in ["A","B","C","D","E","F","G","H","I"]: 
                color = "orange"
            elif elemento in ["1","2","3","4","5","6","7","8","9"]:
                color = "yellow"
            elif elemento == "#":
                color = "grey"
            elif elemento == "J":
                color = "blue"
            elif elemento == "S":
                color = "green"
            elif elemento == ".":
                color = "white"
            elif elemento in ["<",">","^","v"]:
                color = "red"
            elif elemento == "O":
                color = "purple"
            else:
                color = "white"
            etiqueta = tk.Label(marco,text =elemento,width=3,height=2,bg=color,borderwidth=1)
            etiqueta.grid(row=fil, column=col)

#E: mapa
#S:
#R:
def iniciar_nivel(mapa):
    global marco
    marco= tk.Frame(ventana, bg="black")
    marco.pack()

    matriz = cargar_mapa(mapa) #aqui debo interactur con la interfaz
    matriz_f = matriz_segundo_plano(matriz)
    posicion = buscar_posicion(matriz)
    actualizar_interfaz(matriz)
    llaves = [0]
    movimientos = obtenerMovimiento(mapa)
    movimientos[0] = int(movimientos[0])
    ventana.bind("<KeyPress>",lambda event:juego(event,matriz, posicion, llaves,movimientos,matriz_f))
#E: event,matriz,posicion,llaves,movimientos,matriz_f
#S: 
#R:
def juego(event,matriz,posicion,llaves,movimientos,matriz_f):
    tecla = event.keysym
    if detectar_movimiento(tecla,matriz,posicion):
        if movimiento_puerta(tecla,matriz,posicion,llaves):
            print("puerta abierta")
        if movimiento_salida(tecla,matriz,posicion):
            movimiento[0]-= 1
            actualizar_interfaz(matriz)
            return chiken_winner()
        if movimiento_jugador(tecla,matriz,posicion,llaves):
            movimientos[0]-=1
            actualizar_interfaz(matriz)
            if movimientos[0] == 0:
                return game_over()
            if movimiento_guardianes(matriz,matriz_f): #nota: que retorne False si no atrapo al jugador
                return game_over()
            else:
                actualizar_interfaz(matriz)
#E: matriz
#S: retorn el indice de la posicion de "J" en la matriz
#R: n/a
def buscar_posicion(matriz):
    fil = 0
    for lista in matriz:
        col = 0
        for i in lista:
            if i == "J":
                return [fil,col]
            col+= 1
        fil+= 1
#E: tecla,matriz,posicion,llaves
#S: retorna False si no cumple las condiciones o retorna la funcion ganadora si las cumple
#R: n/a
def movimiento_puerta(tecla,matriz,posicion,llaves):
    puerta = ["A","B","C","D","E","F","G","H","I"]
    if tecla == "w":
        for i in range(len(puerta)-1):
            if matriz[posicion[0]-1][posicion[1]] == puerta[i]:
                if int(llaves[0]) == i+1:
                    matriz[posicion[0]-1][posicion[1]] = "."
                #aqui deberia notificar que falta objetos por recoger
        return False
    elif tecla == "s":
        for i in range(len(puerta)-1):
            if matriz[posicion[0]+1][posicion[1]] == puerta[i]:
                if int(llaves[0]) == i+1:
                    matriz[posicion[0]+1][posicion[1]] = "."
        return False
    elif tecla == "d":
            for i in range(len(puerta)-1):
                if matriz[posicion[0]][posicion[1]+1] == puerta[i]:
                    if int(llaves[0]) == i+1:
                        matriz[posicion[0]][posicion[1]+1] = "."
            return False
    elif tecla == "a":
            for i in range(len(puerta)-1):
                if matriz[posicion[0]][posicion[1]-1] == puerta[i]:
                    if int(llaves[0]) == i+1:
                        matriz[posicion[0]][posicion[1]-1] = "."
            return False
#E: tecla,matriz,posicion,llaves
#S: retorna True o False segun cumple las condiciones/ modifica la matriz directamente
#R: n/a
def movimiento_jugador(tecla,matriz,posicion,llaves):
    llave = ["1","2","3","4","5","6","7","8","9"]
    guardias = [">","<","^","v","O"]
    if tecla == "w":
        if matriz[posicion[0]-1][posicion[1]] == ".":
            matriz[posicion[0]][posicion[1]] = "."
            matriz[posicion[0]-1][posicion[1]] = "J"
            posicion[0]-= 1
            return True
        if matriz[posicion[0]-1][posicion[1]] == "*":
            matriz[posicion[0]][posicion[1]] = "."
            matriz[posicion[0]-1][posicion[1]] = "J"
            posicion[0]-= 1
            return True
        for i in llave:
            if matriz[posicion[0]-1][posicion[1]] == i:
                matriz[posicion[0]][posicion[1]] = "."
                matriz[posicion[0]-1][posicion[1]] = "J"
                llaves[0]  = i
                posicion[0]-= 1
                return True
        for i in guardias:
            if matriz[posicion[0]-1][posicion[1]] == i:
                return game_over()
        return False
    elif tecla == "s":
        if matriz[posicion[0]+1][posicion[1]] == ".":
            matriz[posicion[0]][posicion[1]] = "."
            matriz[posicion[0]+1][posicion[1]] = "J"
            posicion[0]+= 1
            return True
        if matriz[posicion[0]+1][posicion[1]] == "*":
                matriz[posicion[0]][posicion[1]] = "."
                matriz[posicion[0]+1][posicion[1]] = "J"
                posicion[0]+= 1
                return True
        for i in llave:
            if matriz[posicion[0]+1][posicion[1]] == i:
                matriz[posicion[0]][posicion[1]] = "."
                matriz[posicion[0]+1][posicion[1]] = "J"
                llaves[0]  = i
                posicion[0]+= 1
                return True
        for i in guardias:
            if matriz[posicion[0]+1][posicion[1]] == i:
                return game_over()
        return False
    elif tecla == "d":  
        if matriz[posicion[0]][posicion[1]+1] == ".":
            matriz[posicion[0]][posicion[1]] = "."
            matriz[posicion[0]][posicion[1]+1] = "J"
            posicion[1]+= 1
            return True
        if matriz[posicion[0]][posicion[1]+1] == "*":
            matriz[posicion[0]][posicion[1]] = "."
            matriz[posicion[0]][posicion[1]+1] = "J"
            posicion[1]+= 1
            return True
        for i in llave:
            if matriz[posicion[0]][posicion[1]+1] == i:
                matriz[posicion[0]][posicion[1]] = "."
                matriz[posicion[0]][posicion[1]+1] = "J"
                llaves[0]  = i
                posicion[1]+= 1
                return True
        for i in guardias:
            if matriz[posicion[0]][posicion[1]+1] == i:
                return game_over()
        return False
    elif tecla == "a":  
        if matriz[posicion[0]][posicion[1]-1] == ".":
            matriz[posicion[0]][posicion[1]] = "."
            matriz[posicion[0]][posicion[1]-1] = "J"
            posicion[1]-= 1
            return True
        
        if matriz[posicion[0]][posicion[1]-1] == "*":
            matriz[posicion[0]][posicion[1]] = "."
            matriz[posicion[0]][posicion[1]-1] = "J"
            posicion[1]-= 1
            return True
        for i in llave:
            if matriz[posicion[0]][posicion[1]-1] == i:
                matriz[posicion[0]][posicion[1]] = "."
                matriz[posicion[0]][posicion[1]-1] = "J"
                llaves[0] = i
                posicion[1]-= 1
                return True
        for i in guardias:
            if matriz[posicion[0]][posicion[1]-1] == i:
                return game_over()
        return False

#E: tecla,matriz,posicion
#S: retorna True o False segun cumple las condiciones/ modifica la matriz directamente
#R: n/a
def movimiento_salida(tecla,matriz,posicion):
    if tecla == "w":
        if matriz[posicion[0]-1][posicion[1]] == "S":
            if verificar_objetos(matriz):
                matriz[posicion[0]][posicion[1]] = "."
                matriz[posicion[0]-1][posicion[1]] = "J"
                return True
        return False
    elif tecla == "s":
        if matriz[posicion[0]+1][posicion[1]] == "S":
            if verificar_objetos(matriz):
                matriz[posicion[0]][posicion[1]] = "."
                matriz[posicion[0]+1][posicion[1]] = "J"
                return True
        return False
    elif tecla == "d":  
        if matriz[posicion[0]][posicion[1]+1] == "S":
            if verificar_objetos(matriz):
                matriz[posicion[0]][posicion[1]] = "."
                matriz[posicion[0]][posicion[1]+1] = "J"
                return True
        return False
    elif tecla == "a":  
        if matriz[posicion[0]][posicion[1]-1] == "S":
            if verificar_objetos(matriz):
                matriz[posicion[0]][posicion[1]] = "."
                matriz[posicion[0]][posicion[1]-1] = "J"
                return True
        return False

#E: matriz
#S: retorna matriz2
#R: n/a
def matriz_segundo_plano(matriz):
    matriz2 = []
    for fila in matriz:
        temp = []
        for col in fila:
            temp+= [0]
        matriz2 += [temp]
    return matriz2

#E:matriz, matriz2, fila, col
#S: modifica la matriz y matriz2, se encarga de restaurar los objetos
#R: n/a
def restaurar_objeto(matriz, matriz2, fila, col):
    if matriz2[fila][col] != 0:
        matriz[fila][col] = matriz2[fila][col]
        matriz2[fila][col] = 0
    else:
        matriz[fila][col] = "."

#E: matriz, matriz2
#S: retorna True si algun guardia o vigilante atrapa el jugador
#R: n/a
def movimiento_guardianes(matriz, matriz2):
    obstaculos = ["#","A","B","C","D","E","F","G","H","I"]
    posiciones = []
    for fila in range(len(matriz)):
        for col in range(len(matriz[fila])):
            if matriz[fila][col] in [">","<","^","v","O"]:
                posiciones+= [[fila,col]]

    for posicion in posiciones:
        fila = posicion[0]
        col = posicion[1]


        if matriz[fila][col] == ">":
            if matriz[fila][col+1] == "J":
                return True
            if matriz[fila][col+1] in obstaculos:
                matriz[fila][col] = "<"
            elif matriz[fila][col+1] == ".":
                restaurar_objeto(matriz,matriz2,fila,col)
                matriz[fila][col+1] = ">"
            else:
                restaurar_objeto(matriz,matriz2,fila,col)
                matriz2[fila][col+1] = matriz[fila][col+1]
                matriz[fila][col+1] = ">"

        elif matriz[fila][col] == "<":
            if matriz[fila][col-1] == "J":
                return True
            if matriz[fila][col-1] in obstaculos:
                matriz[fila][col] = ">"
            elif matriz[fila][col-1] == ".":
                restaurar_objeto(matriz,matriz2,fila,col)
                matriz[fila][col-1] = "<"
            else:
                restaurar_objeto(matriz,matriz2,fila,col)
                matriz2[fila][col-1] = matriz[fila][col-1]
                matriz[fila][col-1] = "<"

        elif matriz[fila][col] == "^":
            if matriz[fila-1][col] == "J":
                return True
            if matriz[fila-1][col] in obstaculos:
                matriz[fila][col] = "v"
            elif matriz[fila-1][col] == ".":
                restaurar_objeto(matriz,matriz2,fila,col)
                matriz[fila-1][col] = "^"
            else:
                restaurar_objeto(matriz,matriz2,fila,col)
                matriz2[fila-1][col] = matriz[fila-1][col]
                matriz[fila-1][col] = "^"

        elif matriz[fila][col] == "v":
            if matriz[fila+1][col] == "J":
                return True
            if matriz[fila+1][col] in obstaculos:
                matriz[fila][col] = "^"
            elif matriz[fila+1][col] == ".":
                restaurar_objeto(matriz,matriz2,fila,col)
                matriz[fila+1][col] = "v"
            else:
                restaurar_objeto(matriz,matriz2,fila,col)   
                matriz2[fila+1][col] = matriz[fila+1][col]
                matriz[fila+1][col] = "v"

        elif matriz[fila][col] == "O":
            if matriz[fila-1][col] == "J":
                matriz[fila-1][col] = "O"
                matriz[fila][col] = "."
                return True
            if matriz[fila+1][col] == "J":
                matriz[fila+1][col] = "0"
                matriz[fila][col] = "."
                return True
            if matriz[fila][col+1] == "J":
                matriz[fila][col+1] = "O"
                matriz[fila][col] = "."
                return True
            if matriz[fila][col-1] == "J":
                matriz[fila][col-1] = "O"
                matriz[fila][col] = "."
                return True

            #verificacion horizontal
            for i in range(len(matriz[fila])):
                if matriz[fila][i] == "J":
                    if i>col:
                        if no_obstaculos_h(matriz,fila,col,i,obstaculos):
                            if matriz[fila][col+1] == ".":
                                matriz[fila][col+1] = "O"
                                matriz[fila][col] = "."
                            else:
                                matriz2[fila][col+1] = matriz[fila][col+1]
                                matriz[fila][col+1] = "O"
                                matriz[fila][col] = "."
                    else:
                        if no_obstaculos_h(matriz,fila,i,col,obstaculos):
                            if matriz[fila][col-1] == ".":
                                matriz[fila][col-1] = "O"
                                matriz[fila][col] = "."
                            else:
                                matriz2[fila][col-1] = matriz[fila][col-1]
                                matriz[fila][col-1] = "O"
                                matriz[fila][col] = "."
            for i in range(len(matriz)):
                if matriz[i][col] == "J":
                    if i>fila:
                        if no_obstaculos_v(matriz,col,fila,i,obstaculos):
                            if matriz[fila+1][col] == ".":
                                matriz[fila+1][col] = "O"
                                matriz[fila][col] = "."
                            else:
                                matriz2[fila+1][col] = matriz[fila+1][col]
                                matriz[fila+1][col] = "O"
                                matriz[fila][col] = "."
                    else:
                        if no_obstaculos_v(matriz,col,i,fila,obstaculos):
                            if matriz[fila-1][col] == ".":
                                matriz[fila-1][col] = "O"
                                matriz[fila][col] = "."
                            else:
                                matriz2[fila-1][col] = matriz[fila-1][col]
                                matriz[fila-1][col] = "O"
                                matriz[fila][col] = "."
#E: matriz,fila,menor,mayor,obstaculos
#S: retorna False si encuentra un obstaculo entre los dos indices
#R: n/a
def no_obstaculos_h(matriz,fila,menor,mayor,obstaculos):
    for n in range (menor,mayor):
        for ob in obstaculos:
            if matriz[fila][n] == ob:
                return False
    return True
#E: matriz,fila,menor,mayor,obstaculos
#S: retorna False si encuentra un obstaculo entre los dos indices
#R: n/a
def no_obstaculos_v(matriz,col,menor,mayor,obstaculos):
    for n in range (menor,mayor):
        for ob in obstaculos:
            if matriz[n][col] == ob:
                return False
    return True
#E: funcion
#S: se encarga de borrar y ejecuta el argumento
#R: n/a
def cambio(funcion):
    for widget in ventana.winfo_children():
        widget.destroy()
    funcion()
#E: n/a
#S: nterfaz con botones que manda a otras ventanas
#R: n/a
def mostrar_menu():
    menu = tk.Frame(ventana, bg="grey")
    menu.pack(fill="both", expand=True)
    titulo = tk.Label(menu, text = "Menu principal")
    titulo.pack(pady=15)
    iniciar = tk.Button(menu,text="Inciiar partida",command=lambda: cambio(mostrar_niveles))
    iniciar.pack(pady=15)
    continuar = tk.Button(menu,text="Continuar partida",command=lambda: cambio(continuarPartida))
    continuar.pack(pady=15)
    marcas = tk.Button(menu,text="Mejores marcas",command=lambda: cambio(mostrar_marcas))
    marcas.pack(pady=15)
    salir = tk.Button(menu,text="sALIR",command=ventana.destroy)
    salir.pack(pady=15)

#E: n/a
#S: interfaz con botones que seleciona niveles
#R: n/a
def mostrar_niveles():
    pantalla = tk.Frame(ventana)
    pantalla.pack()
    titulo= tk.Label(pantalla,text= "Seleccion de nivel")
    titulo.pack()

    movimientos1 = obtenerMovimiento("nivel1.txt")
    movimientos2 = obtenerMovimiento("nivel2.txt")
    movimientos3 = obtenerMovimiento("nivel3.txt")
    movimientos4 = obtenerMovimiento("nivel4.txt")
    movimientos5 = obtenerMovimiento("nivel5.txt")

    lvl1 = tk.Button(pantalla,text="Nivel 1 - Movimientos: " + str(movimientos1[0]),command=lambda: cambio(lambda: iniciar_nivel("nivel1.txt")))
    lvl1.pack()
    lvl2 = tk.Button(pantalla,text="Nivel 2",command=lambda: cambio(lambda: iniciar_nivel("nivel2.txt")))
    lvl2.pack()
    lvl3 = tk.Button(pantalla,text="Nivel 3",command=lambda: cambio(lambda: iniciar_nivel("nivel3.txt")))
    lvl3.pack()
    lvl4 = tk.Button(pantalla,text="Nivel 4",command=lambda: cambio(lambda: iniciar_nivel("nivel4.txt")))
    lvl4.pack()
    lvl5 = tk.Button(pantalla,text="Nivel 5",command=lambda: cambio(lambda: iniciar_nivel("nivel5.txt")))
    lvl5.pack()
    regresar = tk.Button(pantalla,text="Regresar Menu",command=lambda: cambio(mostrar_menu))
    regresar.pack()

#E: n/a
#S: interfaz que muestra las mejores marcas
#R: n/a
def mostrar_marcas():
    pantalla = tk.Frame(ventana)
    pantalla.pack()
    titulo = tk.Label(pantalla,text= "mejores marcas")
    titulo.pack()
    regresar = tk.Button(pantalla,text="Regresar Menu",command=lambda: cambio(mostrar_menu))
    regresar.pack()

#E: n/a
#S: interfaz que muestra los niveles disponibles
#R: n/a
def continuarPartida(): #temporal
    mostrar_niveles()

#E: n/a
#S: interfaz que cumple la funcion de obtener el nombre XD
#R: n/a
def mostrar_registro():
    pantalla=tk.Frame(ventana)
    pantalla.pack(fill="both", expand=True)

    titulo=tk.Label(pantalla, text="Bienvenido al laberinto")
    titulo.pack(pady=10)

    texto= tk.Label(pantalla, text="Ingrese su nombre:")
    texto.pack()
    entrada =tk.Entry(pantalla)
    entrada.pack(pady=5)
    boton =tk.Button(pantalla,text="Continuar",command=lambda: registrarJugador(entrada.get()))
    boton.pack(pady=10)

#E: n/a
#S: interfaz que cumple la funcion de obtener el nombre XD
#R: n/a
def registrarJugador(nombre):
    global jugador
    if nombre.strip() != "":
        jugador = nombre.strip
        cambio(mostrar_menu)
    else:
        print("Porfavor ingrese un nombre :P")
ventana = tk.Tk()
ventana.geometry("600x500")
ventana.title("PY2_Laberinto")

mostrar_registro()

ventana.mainloop()