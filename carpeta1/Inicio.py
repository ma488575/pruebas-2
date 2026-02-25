from PIL import Image, ImageTk
import tkinter as tk
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from form.registrarse import AppR
from form.login import AppS
ventana = tk.Tk()

ventana.title("Inicio")
ventana.geometry("600x700+500+100")
ventana.minsize(600,200)
ventana.maxsize(700, 800)
logo_pil = Image.open("imagenes/icono.png")
logo_tamaño = logo_pil.resize((200,150))
logo_tk = ImageTk.PhotoImage(logo_tamaño)
canva = tk.Canvas(ventana, width=300, height=300)
canva.place(x=10, y=10)

#para poner icono

logo_fondo_pil= Image.open("imagenes/logo.png")
logo_fondo_tk = ImageTk.PhotoImage(logo_fondo_pil)

icono = ImageTk.PhotoImage(file="imagenes/logo.png")
ventana.iconphoto(False, icono)



icibi_pil = Image.open("imagenes/icbi.png")
icbi_tamaño = icibi_pil.resize((200,150))
icibi_tk = ImageTk.PhotoImage(icbi_tamaño)
canva3 = tk.Canvas(ventana, width=300, height=300)
canva3.place(x=350, y=10)
canva3.create_image(0,0, image=icibi_tk, anchor="nw")



canva.create_image(0,0, image=logo_tk, anchor="nw")
canva2 = tk.Canvas(ventana, width=300 , height=400, bd=5, relief="solid", background='blue')
etiqueta = tk.Label(canva2 ,
                    text=(
                        "PROYECTO ALQUIMASTER   \n"
                        "\n"
                        "Docente: \n"
                        "\n"
                        "DCC.Martha Idalid Rivera Gonzáles\n"
                        "\n"
                        "Integrantes:\n"
                        "\n"
                        "Martinez Angeles Mario Rodrigo\n"
                        "\n"
                        "Linares Carrada Jasiel\n"
                    ), image=logo_fondo_tk,compound="center")
etiqueta.config(fg="black", font=("Arial",20, "bold"))

def sesion_abrir():
    AppS(ventana)
    
def registrarse_abrir():
    AppR(ventana)
    

    
btn_inicio = ttk.Button(ventana, text="Iniciar seción", bootstyle="primary", command=sesion_abrir)
btn_registrarse = ttk.Button(ventana, text="Registrarse", bootstyle="primary", command=registrarse_abrir)
#btn_inicio.config(
#    fg="black",
#    font=("Arial",10,"bold")
#)
btn_inicio.place(x=200, y=650)
btn_registrarse.place(x=300, y=650)
canva2.place(x=50, y=200)
etiqueta.pack()
ventana.mainloop()