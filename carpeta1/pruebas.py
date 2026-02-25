import tkinter as tk

root = tk.Tk()
root.geometry("300x200")

# Crear botón con estilo personalizado
btn = tk.Button(
    root, 
    text="Botón Elegante",
    bg="#4CAF50",          # Color de fondo
    fg="white",             # Color de texto
    activebackground="#45a049",  # Color al presionar
    activeforeground="white",
    font=('Segoe UI', 12),
    padx=20,
    pady=10,
    relief="flat",         # Sin bordes 3D
    borderwidth=0,
    highlightthickness=2,
    highlightbackground="#388E3C",
    highlightcolor="#388E3C",
    cursor="hand2"         # Cambiar cursor al pasar
)
btn.pack(pady=50)

# Efecto hover adicional
def on_enter(e):
    btn.config(bg="#45a049")
    
def on_leave(e):
    btn.config(bg="#4CAF50")

btn.bind("<Enter>", on_enter)
btn.bind("<Leave>", on_leave)

canvas = tk.Canvas(root, width=300, height=50, bg="white", highlightthickness=0)
canvas.pack(pady=40)

# Dibujar rectángulo redondeado como fondo
def rounded_rect(x1, y1, x2, y2, radius=20, **kwargs):
    points = [
        x1+radius, y1,
        x2-radius, y1,
        x2, y1,
        x2, y1+radius,
        x2, y2-radius,
        x2, y2,
        x2-radius, y2,
        x1+radius, y2,
        x1, y2,
        x1, y2-radius,
        x1, y1+radius,
        x1, y1,
    ]
    return canvas.create_polygon(points, smooth=True, **kwargs)

rounded_rect(10, 10, 290, 40, radius=15, fill="#d1e7dd")

root.mainloop()