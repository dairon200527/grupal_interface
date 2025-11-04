import sqlite3

# Crear pedido
def save_order(productos, total):
    con = sqlite3.connect("mercado.db")
    cur = con.cursor()

    cur.execute("INSERT INTO pedidos(total) VALUES(?)", (total,))
    pedido_id = cur.lastrowid  # Obtener ID del pedido insertado

    for p, price in productos:
        cur.execute(
            "INSERT INTO detalle_pedido(pedido_id, producto, precio) VALUES (?,?,?)",
            (pedido_id, p, price)
        )

    con.commit()
    con.close()
    return pedido_id


# Obtener pedidos
def get_orders():
    con = sqlite3.connect("mercado.db")
    cur = con.cursor()

    cur.execute("""
        SELECT p.id, d.producto, d.precio, p.total
        FROM pedidos p
        JOIN detalle_pedido d ON p.id = d.pedido_id
        ORDER BY p.id
    """)

    data = cur.fetchall()
    con.close()
    return data


# (Opcional extra) Eliminar pedido por id
def delete_order(order_id):
    con = sqlite3.connect("mercado.db")
    cur = con.cursor()

    cur.execute("DELETE FROM detalle_pedido WHERE pedido_id = ?", (order_id,))
    cur.execute("DELETE FROM pedidos WHERE id = ?", (order_id,))

    con.commit()
    con.close()


if __name__ == "__main__":
    # Pruebas para verificar
    print("Pedidos almacenados:")
    rows = get_orders()
    for r in rows:
        print(r)
