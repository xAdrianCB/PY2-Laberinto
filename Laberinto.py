import tkinter as tk

ventana = tk.Tk()
ventana.geometry("400x400")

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