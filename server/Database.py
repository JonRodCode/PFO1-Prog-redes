import sqlite3
from datetime import datetime


class BaseDeDatos:
    def __init__(self, nombreDb="mensajes.db"):
        self.nombreDb = nombreDb
        self.inicializar()

    def inicializar(self):
        try:
            with sqlite3.connect(self.nombreDb) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS mensajes (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        contenido TEXT NOT NULL,
                        fecha_envio TEXT NOT NULL,
                        ip_cliente TEXT NOT NULL
                    )
                """)
        except sqlite3.Error as e:
            print(f"[ERROR DB] {e}")

    def conectar(self):
        try:
            return sqlite3.connect(self.nombreDb)
        except sqlite3.Error as e:
            print(f"[ERROR DB - CONEXIÓN] {e}")
            return None
        
    def guardar(self, contenido, ip_cliente):

        #Intentamos conectar la db y si hay algun problema se retorna un 0, para determinar especificamente ese error
        conn = self.conectar()
        if conn is None:
            return 0       
         
        try:
            cursor = conn.cursor()
            fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            cursor.execute("""
                INSERT INTO mensajes (contenido, fecha_envio, ip_cliente)
                VALUES (?, ?, ?)
            """, (contenido, fecha, ip_cliente))
            conn.commit()
            return fecha
        except sqlite3.Error as e:
            print(f"[ERROR DB] {e}")
            return 1
        finally:
            conn.close()