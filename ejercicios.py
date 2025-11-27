import random
import string
from tkinter import simpledialog, messagebox

def variables_tipos():
    nombre = simpledialog.askstring("Entrada", "Ingresa tu nombre:")
    edad = simpledialog.askinteger("Entrada", "Ingresa tu edad:")
    altura = simpledialog.askfloat("Entrada", "Ingresa tu altura en metros:")
    estudiante = messagebox.askyesno("Pregunta", "¿Eres estudiante?")

    messagebox.showinfo("Resultado", f"{nombre}, {edad} años, {altura}m, estudiante: {estudiante}")

def operadores_aritmeticos():
    a = simpledialog.askfloat("Entrada", "Primer número:")
    b = simpledialog.askfloat("Entrada", "Segundo número:")
    messagebox.showinfo("Resultado",
                        f"Suma: {a + b}\nResta: {a - b}\nMultiplicación: {a * b}\nDivisión: {a / b}")

def operadores_logicos():
    x = simpledialog.askinteger("Entrada", "Ingresa un número:")
    resultado = "Está entre 1 y 9" if 1 < x < 10 else "Fuera de rango"
    messagebox.showinfo("Resultado", resultado)

def funciones_recursividad():
    def factorial(n):
        return 1 if n == 0 else n * factorial(n-1)

    n = simpledialog.askinteger("Entrada", "Número para factorial:")
    messagebox.showinfo("Resultado", f"Factorial = {factorial(n)}")

def loop_for():
    limite = simpledialog.askinteger("Entrada", "Límite a contar:")
    salida = "\n".join(str(i) for i in range(1, limite + 1))
    messagebox.showinfo("Conteo", salida)

def loop_while():
    limite = simpledialog.askinteger("Entrada", "Límite a contar:")
    i, salida = 1, ""
    while i <= limite:
        salida += str(i) + "\n"
        i += 1
    messagebox.showinfo("Conteo", salida)

def listas_manipulacion():
    datos = simpledialog.askstring("Entrada", "Ingresa números separados por espacio:")
    lista = [int(x) for x in datos.split()]
    lista.append(100)
    messagebox.showinfo("Resultado", f"Lista actualizada: {lista}")

def promedio_lista():
    datos = simpledialog.askstring("Entrada", "Números separados por espacio:")
    lista = [float(x) for x in datos.split()]
    messagebox.showinfo("Promedio", f"{sum(lista) / len(lista)}")

def palindromo():
    palabra = simpledialog.askstring("Entrada", "Ingresa una palabra:")
    messagebox.showinfo("Resultado", f"¿Es palíndromo? {palabra == palabra[::-1]}")

def contador_vocales():
    texto = simpledialog.askstring("Entrada", "Ingresa un texto:")
    cantidad = sum(c.lower() in "aeiou" for c in texto)
    messagebox.showinfo("Vocales", f"Cantidad: {cantidad}")

def conversor_temperatura():
    c = simpledialog.askfloat("Entrada", "Temperatura en °C:")
    f = c * 9/5 + 32
    messagebox.showinfo("Resultado", f"{c}°C = {f}°F")

def adivina_numero():
    limite = simpledialog.askinteger("Entrada", "Límite máximo:")
    secreto = random.randint(1, limite)
    intento = simpledialog.askinteger("Adivina", "Número adivinado:")
    messagebox.showinfo("Resultado", "Correcto 🎉" if intento == secreto else f"Incorrecto, era {secreto}")

def generador_contrasena():
    longitud = simpledialog.askinteger("Entrada", "Longitud de la contraseña:")
    chars = string.ascii_letters + string.digits + string.punctuation
    password = "".join(random.choice(chars) for _ in range(longitud))
    messagebox.showinfo("Contraseña", password)
