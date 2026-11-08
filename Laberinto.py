import tkinter as tk

ventana = tk.Tk()
ventana.geometry("400x400")

ventana.bind("<KeyPress>", detectar_tecla)
ventana.mainloop()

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

     
#E: aa
#S:
#R:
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

def iniciar_nivel():
    matriz = cargar_archivo("nivel.txt") #aqui debo interactur con la interfaz
    posicion = buscar_posicion(matriz)
    llaves = []
    movimientos = 0 #no he definido cuantos movimientos son el limite
    objetos = 0
    ventana.bind("<KeyPress>",lambda event:juego(event,matriz, posicion, llaves, objetos,movimientos))
#E: n/a
#S:
#R:
def juego(matriz,posicion,llaves,movimientos):
    while True:
        tecla = event.keysym
        if detectar_movimiento(tecla,matriz,posicion):
            if movimiento_jugador(tecla,matriz,posicion,llaves):
                movimientos-=1
                if movimientos == 0:
                    return game_over()
                if movimiento_guardianes(matriz): #nota: que retorne False si no atrapo al jugador
                    return game_over()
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