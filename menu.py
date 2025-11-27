import tkinter as tk
from tkinter import messagebox
from ejercicios import *

ventana = tk.Tk()
ventana.title("Menú de Ejercicios Python")
ventana.geometry("420x550")
ventana.config(bg="#1e1e1e")

titulo = tk.Label(ventana, text="MENÚ DE EJERCICIOS", font=("Arial", 18, "bold"), bg="#1e1e1e", fg="white")
titulo.pack(pady=10)

def ejecutar(funcion):
    try:
        funcion()
    except Exception as e:
        messagebox.showerror("Error", str(e))

botones = [
    ("1. Variables y Tipos de Datos", variables_tipos),
    ("2. Operadores Aritméticos", operadores_aritmeticos),
    ("3. Operadores Lógicos y Condicionales", operadores_logicos),
    ("4. Funciones y Recursividad", funciones_recursividad),
    ("5. Loop For", loop_for),
    ("6. Loop While", loop_while),
    ("7. Listas y Manipulación", listas_manipulacion),
    ("8. Promedio de una lista", promedio_lista),
    ("9. Palíndromo", palindromo),
    ("10. Contador de vocales", contador_vocales),
    ("11. Conversor de temperatura", conversor_temperatura),
    ("12. Adivina el número", adivina_numero),
    ("13. Generador de contraseñas", generador_contrasena)
]

for texto, funcion in botones:
    tk.Button(ventana, text=texto, width=35, height=2,
              command=lambda f=funcion: ejecutar(f),
              bg="#0078D7", fg="white", font=("Arial", 10, "bold")).pack(pady=3)

tk.Button(ventana, text="Salir", width=35, height=2, bg="#FF4747", fg="white",
          font=("Arial", 11, "bold"), command=ventana.destroy).pack(pady=10)

ventana.mainloop()
