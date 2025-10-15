import tkinter as tk
from tkinter import messagebox, simpledialog, Toplevel
import numpy as np

"""Mostrar los pasos y el resultado final"""
def mostrar_resultado(titulo, pasos, resultado):
    texto = "\n".join(pasos) + f"\n\nResultado final:\n{resultado}"
    messagebox.showinfo(titulo, texto)

""" Mostrar instrucciones"""
def ventana_instrucciones(titulo, texto, callback):
    win = Toplevel()
    win.title(titulo)
    win.geometry("360x220")
    tk.Label(win, text=texto, wraplength=330, justify="left").pack(pady=20)
    tk.Button(win, text="Siguiente", width=15, command=lambda: (win.destroy(), callback())).pack(pady=10)
    win.grab_set()
    win.wait_window()

""" Calcular la inversa de una matriz"""
def inversa():
    def pedir_datos():
        n = simpledialog.askinteger("Inversa", "Tamaño (n x n):")
        if not n: return
        A = []
        for i in range(n):
            fila = simpledialog.askstring("Fila", f"Fila {i+1} (comas):")
            if not fila: return
            A.append(list(map(float, fila.split(','))))
        A = np.array(A)
        try:
            inv = np.linalg.inv(A)
            mostrar_resultado("Inversa", [f"Matriz A:\n{A}"], np.round(inv,4))
        except:
            messagebox.showerror("Error", "La matriz no tiene inversa.")
    ventana_instrucciones(
        "Cómo ingresar datos",
        "1️ Ingresa el tamaño n (ej. 3 para una matriz 3x3)\n"
        "2️ Luego escribe cada fila separando los números con comas.\n"
        "   Ejemplo: 2,1,3",
        pedir_datos
    )

"""Multiplicar dos matrices"""
def multiplicar():
    def pedir_datos():
        m = simpledialog.askinteger("A", "Filas de A:")
        n = simpledialog.askinteger("A", "Columnas de A:")
        p = simpledialog.askinteger("B", "Columnas de B:")
        if not all([m,n,p]): return
        A = [list(map(float, simpledialog.askstring("A", f"Fila {i+1}:").split(','))) for i in range(m)]
        B = [list(map(float, simpledialog.askstring("B", f"Fila {i+1}:").split(','))) for i in range(n)]
        try:
            C = np.dot(A,B)
            mostrar_resultado("Multiplicación", [f"A:\n{A}", f"B:\n{B}"], np.round(C,3))
        except:
            messagebox.showerror("Error", "Dimensiones incompatibles.")
    ventana_instrucciones(
        "Cómo ingresar datos",
        "1️ Ingresa las dimensiones de las matrices A y B.\n"
        "2️ Escribe cada fila separando los números con comas.\n"
        "3️ Las dimensiones puede ser de 3x2, 2x3 y de 2x3, 3x2.\n"
        "   Ejemplo: 1,2,3",
        pedir_datos
    )

""" Resolver sistema de ecuaciones lineales"""
def sistemas():
    def pedir_datos():
        n = simpledialog.askinteger("Sistema", "Tamaño del sistema:")
        if not n: return
        win = Toplevel()
        win.title("Método")
        win.geometry("230x130")
        metodo = tk.StringVar()
        tk.Label(win, text="Elige método:").pack(pady=8)
        tk.Button(win, text="Cramer", width=18, command=lambda:(metodo.set("cramer"), win.destroy())).pack(pady=5)
        tk.Button(win, text="Gauss", width=18, command=lambda:(metodo.set("gauss"), win.destroy())).pack(pady=5)
        win.wait_window()
        if not metodo.get(): return

        A = [list(map(float, simpledialog.askstring("A", f"Fila {i+1}:").split(','))) for i in range(n)]
        b = np.array(list(map(float, simpledialog.askstring("b", "Términos independientes:").split(','))))
        A = np.array(A)
        pasos = [f"A:\n{A}\nb:\n{b}"]

        if metodo.get()=="cramer":
            detA = np.linalg.det(A)
            if detA==0:
                return messagebox.showerror("Error","Det(A)=0, sin solución única.")
            sol=[np.linalg.det(np.column_stack((A[:,:i],b,A[:,i+1:]))) / detA for i in range(n)]
        else:
            M=np.hstack([A,b.reshape(-1,1)])
            for i in range(n):
                M[i]=M[i]/M[i,i]
                for j in range(n):
                    if i!=j: M[j]-=M[j,i]*M[i]
                pasos.append(f"Iteración {i+1}:\n{np.round(M,3)}")
            sol=M[:,-1]

        resultado_texto = "\n".join([f"x{i+1} = {int(round(val))}" for i, val in enumerate(sol)])
        mostrar_resultado(f"Sistema por {metodo.get().capitalize()}", pasos, resultado_texto)

    ventana_instrucciones(
        "Cómo ingresar datos",
        "1️ Indica el número de ecuaciones (n).\n"
        "2️ Elige el método: Cramer o Gauss.\n"
        "3️ Ingresa las filas de A separadas por comas.\n"
        "4️ Luego escribe los valores de b.\n"
        "   Ejemplo: 8,4,2",
        pedir_datos
    )

""" Ventana principal"""
root = tk.Tk()
root.title("Álgebra Lineal")
root.geometry("320x280")

tk.Label(root, text="Menú Álgebra Lineal").pack(pady=15)

opciones = [
    ("Inversa de Matriz", inversa),
    ("Multiplicación de Matrices", multiplicar),
    ("Resolver Sistema", sistemas)
]

for texto, func in opciones:
    tk.Button(root, text=texto, width=30, command=func).pack(pady=5)

tk.Button(root, text="Salir", width=30, command=root.destroy).pack(pady=15)

root.mainloop()




