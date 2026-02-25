from tkinter import *
from interfaces.interfaz_fase1 import InterfazFase1
from interfaces.interfaz_fase2 import InterfazFase2
from interfaces.interfaz_fase3 import InterfazFase3
from interfaces.interfaz_fase4 import InterfazFase4
from interfaces.interfaz_fase5 import InterfazFase5
from interfaces.interfaz_fase6 import InterfazFase6
from interfaces.interfaz_fase7 import InterfazFase7

class SistemaQuimica:
    def __init__(self):
        self.ventana = Tk()
        self.ventana.title('QMASTER - Sistema Completo de Química')
        self.ventana.geometry('1000x700')
        self.ventana.resizable(width=0, height=0)
        self.centrar_ventana()
        
        self.fase_actual = 1
        self.total_preguntas = 0
        self.respuestas_correctas = 0
        
        self.mostrar_fase_actual()
        
    def centrar_ventana(self):
        self.ventana.update_idletasks()
        ancho = self.ventana.winfo_width()
        alto = self.ventana.winfo_height()
        x = (self.ventana.winfo_screenwidth() // 2) - (ancho // 2)
        y = (self.ventana.winfo_screenheight() // 2) - (alto // 2)
        self.ventana.geometry(f'{ancho}x{alto}+{x}+{y}')
        
    def mostrar_fase_actual(self):
        for widget in self.ventana.winfo_children():
            widget.destroy()
            
        if self.fase_actual == 1:
            InterfazFase1(self.ventana, self)
        elif self.fase_actual == 2:
            InterfazFase2(self.ventana, self)
        elif self.fase_actual == 3:
            InterfazFase3(self.ventana, self)
        elif self.fase_actual == 4:
            InterfazFase4(self.ventana, self)
        elif self.fase_actual == 5:
            InterfazFase5(self.ventana, self)
        elif self.fase_actual == 6:
            InterfazFase6(self.ventana, self)
        elif self.fase_actual == 7:
            InterfazFase7(self.ventana, self)
            
    def siguiente_fase(self, correcta):
        self.total_preguntas += 1
        if correcta:
            self.respuestas_correctas += 1
            
        if self.fase_actual < 7:
            self.fase_actual += 1
            self.mostrar_fase_actual()
        else:
            self.mostrar_resultado_final()
            
    def mostrar_resultado_final(self):
        for widget in self.ventana.winfo_children():
            widget.destroy()
            
        canva = Canvas(self.ventana, width=1000, height=700, bg='#f5f5f5')
        canva.pack()
        
        titulo = Label(self.ventana, text="RESULTADOS FINALES", 
                      font=('Times', 30, 'bold'), fg="#666a88", bg='#f5f5f5')
        titulo.place(relx=0.5, rely=0.2, anchor=CENTER)
        
        puntaje_texto = f"Puntuación: {self.respuestas_correctas}/{self.total_preguntas}"
        puntaje_label = Label(self.ventana, text=puntaje_texto, 
                             font=('Arial', 24, 'bold'), fg="green", bg='#f5f5f5')
        puntaje_label.place(relx=0.5, rely=0.4, anchor=CENTER)
        
        if self.total_preguntas > 0:
            porcentaje = (self.respuestas_correctas / self.total_preguntas) * 100
            porcentaje_texto = f"Porcentaje de aciertos: {porcentaje:.1f}%"
            porcentaje_label = Label(self.ventana, text=porcentaje_texto, 
                                   font=('Arial', 18), fg="blue", bg='#f5f5f5')
            porcentaje_label.place(relx=0.5, rely=0.5, anchor=CENTER)
        
        if self.respuestas_correctas == self.total_preguntas:
            mensaje = "¡Excelente! Dominas todos los conceptos."
        elif self.respuestas_correctas >= self.total_preguntas * 0.7:
            mensaje = "¡Muy bien! Tienes un buen conocimiento."
        elif self.respuestas_correctas >= self.total_preguntas * 0.5:
            mensaje = "Bien, pero puedes mejorar."
        else:
            mensaje = "Necesitas repasar los conceptos."
            
        mensaje_label = Label(self.ventana, text=mensaje, 
                             font=('Arial', 16), fg="#666a88", bg='#f5f5f5')
        mensaje_label.place(relx=0.5, rely=0.6, anchor=CENTER)
        
        boton_salir = Button(self.ventana, text="Salir", 
                            font=('Arial', 14), command=self.ventana.quit,
                            bg='#4CAF50', fg='white', padx=20, pady=10)
        boton_salir.place(relx=0.5, rely=0.8, anchor=CENTER)

    def iniciar(self):
        self.ventana.mainloop()