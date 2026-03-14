import tkinter as tk
from tkinter import messagebox

class AppInventario:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Gestor de Inventario")
        self.ventana.geometry("350x500")

        self.campos = []
        nombres = ["ID Producto", "Nombre", "Cantidad", "Precio"]

        for nombre in nombres:
            tk.Label(ventana, text=nombre + ":").pack()
            input_text = tk.Entry(ventana)
            input_text.pack(pady=2)
            self.campos.append(input_text)

        self.ent_id, self.ent_nom, self.ent_cant, self.ent_pre = self.campos

        tk.Button(ventana, text="AGREGAR", command=self.agregar, bg="blue", fg="white", width=15).pack(pady=10)

        self.lista = tk.Listbox(ventana, width=45)
        self.lista.pack(pady=5, padx=10)

        tk.Button(ventana, text="LIMPIAR", command=self.limpiar, bg="gray", width=15).pack(pady=10)

    def agregar(self):
        datos = [c.get() for c in self.campos]

        if all(datos):
            formato = f"ID: {datos[0]} | {datos[1]} | Cant: {datos[2]} | $: {datos[3]}"
            self.lista.insert(tk.END, formato)
            for c in self.campos: c.delete(0, tk.END)
        else:
            messagebox.showwarning("Error", "Faltan datos")

    def limpiar(self):
        self.lista.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = AppInventario(root)
    root.mainloop()
