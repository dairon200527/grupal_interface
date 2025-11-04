import sqlite3

def create_db():
    con = sqlite3.connect("mercado.db")
    cur = con.cursor()

    # Tabla de pedidos
    cur.execute("""
        CREATE TABLE IF NOT EXISTS pedidos(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            total REAL
        )
    """)

    # Detalle de pedido
    cur.execute("""
        CREATE TABLE IF NOT EXISTS detalle_pedido(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pedido_id INTEGER,
            producto TEXT,
            precio REAL
        )
    """)

    con.commit()
    con.close()


if __name__ == "__main__":
    create_db()
    print("Base de datos creada correctamente")
