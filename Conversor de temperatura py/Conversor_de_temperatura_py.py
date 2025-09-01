import tkinter as tk
from tkinter import messagebox

def convertir_desde_celsius(c):
    """Convierte Celsius a Fahrenheit y Kelvin"""
    f = (c * 9 / 5) + 32
    k = c + 273.15
    return round(f, 2), round(k, 2)

def convertir_desde_fahrenheit(f):
    """Convierte Fahrenheit a Celsius y Kelvin"""
    c = (f - 32) * 5 / 9
    k = c + 273.15
    return round(c, 2), round(k, 2)

def convertir_desde_kelvin(k):
    """Convierte Kelvin a Celsius y Fahrenheit"""
    c = k - 273.15
    f = (c * 9 / 5) + 32
    return round(c, 2), round(f, 2)

def calcular_temps():
    """Detecta cual campo esta lleno y convierte la temperatura"""
    try:
        if tbCelsius.get():
            c = float(tbCelsius.get())
            f, k = convertir_desde_celsius(c)
            tbFahrenheit.delete(0, tk.END)
            tbKelvin.delete(0, tk.END)
            tbFahrenheit.insert(0, f)
            tbKelvin.insert(0, k)

        elif tbFahrenheit.get():
            f = float(tbFahrenheit.get())
            c, k = convertir_desde_fahrenheit(f)
            tbCelsius.delete(0, tk.END)
            tbKelvin.delete(0, tk.END)
            tbCelsius.insert(0, c)
            tbKelvin.insert(0, k)

        elif tbKelvin.get():
            k = float(tbKelvin.get())
            c, f = convertir_desde_kelvin(k)
            tbCelsius.delete(0, tk.END)
            tbFahrenheit.delete(0, tk.END)
            tbCelsius.insert(0, c)
            tbFahrenheit.insert(0, f)

        else:
            messagebox.showwarning("Advertencia", "Por favor, ingresa un valor en alguno de los campos")

    except ValueError:
        messagebox.showerror("Error", "Entrada invalida. Ingresa solo numeros.")

def limpiar():
    """Limpia todos los campos de entrada"""
    tbCelsius.delete(0, tk.END)
    tbFahrenheit.delete(0, tk.END)
    tbKelvin.delete(0, tk.END)
    messagebox.showinfo("Limpieza", "Se han borrado los valores")

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Conversor Basico de Temperatura")

# Etiquetas
tk.Label(ventana, text="Celsius :").grid(row=0, column=0, padx=10, pady=10)
tk.Label(ventana, text="Fahrenheit :").grid(row=1, column=0, padx=10, pady=10)
tk.Label(ventana, text="Kelvin :").grid(row=2, column=0, padx=10, pady=10)

# Entradas
tbCelsius = tk.Entry(ventana)
tbFahrenheit = tk.Entry(ventana)
tbKelvin = tk.Entry(ventana)

tbCelsius.grid(row=0, column=1, padx=10, pady=10)
tbFahrenheit.grid(row=1, column=1, padx=10, pady=10)
tbKelvin.grid(row=2, column=1, padx=10, pady=10)

# Botones
btnCalcular = tk.Button(ventana, text="Calcular", command=calcular_temps)
btnCalcular.grid(row=3, column=0, columnspan=2, pady=10)

btnLimpiar = tk.Button(ventana, text="Limpiar", command=limpiar)
btnLimpiar.grid(row=4, column=0, padx=10, pady=10)

btnSalir = tk.Button(ventana, text="Salir", command=ventana.quit)
btnSalir.grid(row=4, column=1, padx=10, pady=10)

# Iniciar ventana
ventana.mainloop()