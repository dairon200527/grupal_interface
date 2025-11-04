from tkinter import *
from tkinter import ttk, messagebox
from bbdd import create_db
from crud import save_order, get_orders, delete_order
from PIL import Image, ImageTk
from bbdd import create_db
from crud import save_order, get_orders, delete_order
import os, sys
from PIL import Image, ImageTk

def resource_path(relative_path):
    """Obtiene la ruta absoluta al recurso, incluso cuando se empaqueta con PyInstaller"""
    try:
        # PyInstaller guarda archivos temporales en _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

# Crear DB
create_db()

root = Tk()
root.title("Mini Mercado")
root.geometry("700x1200")
root.resizable(0,0)
root.config(bg="#E8F8F5")  

# Menu arriba
menu_bar = Menu(root)
menu_archivo = Menu(menu_bar, tearoff=0)
menu_archivo.add_command(label="Salir", command=root.quit)
menu_bar.add_cascade(label="Archivo", menu=menu_archivo)

menu_ayuda = Menu(menu_bar, tearoff=0)
menu_ayuda.add_command(label="Acerca de", command=lambda: messagebox.showinfo("Mini Mercado", "App creada por Dairon, Joustin y Kevin."))
menu_bar.add_cascade(label="Ayuda", menu=menu_ayuda)

root.config(menu=menu_bar)

# Productosw
productos = [
    ("Manzana", 2000, "img/manzana.jpg"),
    ("Pera", 2500, "img/pera.jpg"),
    ("Uvas", 3000, "img/uvas.jpg"),
    ("Zanahoria", 1500, "img/zanahoria.jpg"),
    ("Tomate", 1800, "img/tomate.jpg"),
]

carrito = []
imagenes = []

def agregar(nombre, precio):
    carrito.append((nombre, precio))
    messagebox.showinfo("Producto agregado", f"{nombre} añadido al carrito")

# ver carro
def ver_carrito():
    if not carrito:
        messagebox.showwarning("Carrito vacío", "No hay productos todavía")
        return

    top = Toplevel(root)
    top.title("🛒 Carrito")
    top.geometry("420x400")
    top.config(bg="#FDEDEC")

    lista = Listbox(top, width=50, height=10)
    lista.pack(pady=10)

    for p in carrito:
        lista.insert(END, f"{p[0]} - ${p[1]}")

    Button(top, text=" Eliminar seleccionado", bg="#E74C3C", fg="white",
           command=lambda: (lista.delete(lista.curselection()), carrito.pop(lista.curselection()[0]))).pack(pady=3)

    Button(top, text=" Cancelar", bg="#A6ACAF", fg="black",
           command=lambda: (carrito.clear(), top.destroy())).pack(pady=3)

    Button(top, text="Confirmar Compra", bg="#2ECC71", fg="white",
           command=lambda: confirmar(top)).pack(pady=3)

def confirmar(top):
    total = sum(x[1] for x in carrito)
    save_order(carrito, total)
    carrito.clear()
    messagebox.showinfo("Compra Exitosa", f"Total: ${total}")
    top.destroy()

# historial
def ver_historial():
    data = get_orders()
    if not data:
        messagebox.showinfo("Historial", "No hay pedidos aún")
        return

    top = Toplevel(root)
    top.title("Historial de pedidos")
    top.geometry("550x350")

    tree = ttk.Treeview(top, columns=("ID","Producto","Precio","Total"), show="headings")
    tree.pack(fill=BOTH, expand=True)

    tree.heading("ID", text="Pedido")
    tree.heading("Producto", text="Producto")
    tree.heading("Precio", text="Precio")
    tree.heading("Total", text="Total Pedido")

    for row in data:
        tree.insert("", END, values=row)

    Button(top, text="Eliminar pedido", bg="#C0392B", fg="white",
           command=lambda: eliminar(tree)).pack(pady=5)

def eliminar(tree):
    sel = tree.selection()
    if not sel:
        return

    order_id = tree.item(sel)["values"][0]
    delete_order(order_id)
    tree.delete(sel)
    messagebox.showinfo("Eliminado", "Pedido eliminado")

# ui
frame = Frame(root, bg="#E8F8F5")
frame.pack(pady=20)

for i, (nombre, precio, img) in enumerate(productos):
    image = Image.open(resource_path(img))
    image = image.resize((100, 100))
    photo = ImageTk.PhotoImage(image)
    imagenes.append(photo)

    card = Frame(frame, relief="ridge", bd=3, padx=5, pady=5, bg="white")
    card.grid(row=i//2, column=i%2, padx=15, pady=10)

    Label(card, image=photo, bg="white").pack()
    Label(card, text=nombre, font=("Comic Sans MS", 11, "bold"), bg="white").pack()
    Label(card, text=f"${precio}", fg="green", bg="white").pack()
    Button(card, text="Agregar ", font=("Arial", 10, "bold"), bg="#85C1E9",
           command=lambda n=nombre,p=precio: agregar(n,p)).pack(pady=3)

Button(root, text="Ver carrito ", command=ver_carrito, width=20, bg="#58D68D", fg="white").pack(pady=5)
Button(root, text="Mis pedidos", command=ver_historial, width=20, bg="#5DADE2", fg="white").pack(pady=5)

root.mainloop()
