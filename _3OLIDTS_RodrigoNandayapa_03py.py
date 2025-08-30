#IMPORTAMOS las librerias que nos daran el diseño en este caso la libreria 
#tkinter
from cgi import print_form
import tkinter as tk
from tkinter import messagebox
from webbrowser import get
def calcular_temps():
    #En este bloque de códico hacemos las operaciones y aplicamos las formualas
    #para la conversión 
    if(tbCelcius.get() or tbFahrenheit.get() or tbKelvin.get()):
       try:
          print("Calculando Temperatura")
       #Para calcular Celcius
          if (tbCelcius.get()):
            print("Calculando desde celcius")
            ce= float(tbCelcius.get())
            fa= (ce * 9/5) +32
            tbFahrenheit.delete(0, tk.END)
            tbFahrenheit.insert(0, str(round(fa, 2)))
            ke = ce + 273.15
            tbKelvin.delete(0, tk.END)
            tbKelvin.insert(0, str(round(ke, 2)))
            #Para calcular Fahrenheit
          elif (tbFahrenheit.get()):
            print("Calculando desde Fahrenheit")
            fa = float(tbFahrenheit.get())
            ce= (fa - 32)* 5/9
            tbCelcius.delete(0, tk.END)
            tbCelcius.insert(0, str(round(ce, 2)))
            ke= ce+273.15
            tbKelvin.delete(0, tk.END)
            tbKelvin.insert(0, str(round(ke, 2)))

            #Para calcular Kelvin
          elif (tbKelvin.get()):
            print("Calculando desde Kelvin")
            ke = float(tbKelvin.get())

            ce= ke-273.15
            tbCelcius.delete(0, tk.END)
            tbCelcius.insert(0, str(round(ce, 2)))

            fa= (ce * 9/5) +32
            tbFahrenheit.delete(0, tk.END)
            tbFahrenheit.insert(0, str(round(fa, 2)))
            
       except ValueError:
     
        messagebox.showerror()
 
    else:
        messagebox.showwarning(title="Advertencia", message="Los contenedores estan vacios")
       
def limpiar ():
        #print("Limpiando")
        tbCelcius.delete(0, tk.END)
        tbFahrenheit.delete(0, tk.END)
        tbKelvin.delete(0, tk.END)
        messagebox.showinfo(title="limpiando", message="Se estan borrando los valores")

#crear ventana principal

ventana = tk.Tk ()

ventana.title("Conversor basico de temperatura")
#etiquetas
#tk.Label(ventana, text="Celcius:" ).grid(row=0, column=0, padx=10, pady)
lbCelcius = tk.Label(ventana, text="Celcius")
lbCelcius.grid(row=0, column=0, padx=10, pady=10)

lbFahrenheit = tk.Label (ventana, text ="Fahrenheit")
lbFahrenheit.grid (row=1, column=0, padx = 10, pady=10)

lbKelvin= tk.Label(ventana, text="Kelvin")
lbKelvin.grid (row=2, column=0, padx=10, pady=10)

# Creacion de las entradas o Textbox
tbCelcius = tk.Entry(ventana)
tbFahrenheit = tk.Entry(ventana)
tbKelvin = tk.Entry(ventana)
tbCelcius.grid(row=0, column=1, padx=10, pady=10)
tbFahrenheit.grid(row=1, column= 1, padx=10, pady=10 )
tbKelvin.grid(row=2, column=1, padx=10, pady=10)

# Creacion de los botones
btnCalcular = tk.Button (ventana, text="Calcular", command=calcular_temps)
btnLimpiar = tk.Button  (ventana, text="Limpiar", command=limpiar)
btnCalcular.grid(row=3, column=0, columnspan=2, pady=10)
btnLimpiar.grid(row=4, column=0, padx=10, pady=10)
btnSalir = tk.Button (ventana, text= "Salir", command=ventana.quit)
btnSalir.grid(row=4, column=1, padx=10, pady= 10)

ventana.mainloop()



