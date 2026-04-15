from server.Servidor import Servidor
from server.Database import BaseDeDatos

if __name__ == "__main__":
    db = BaseDeDatos()
    servidor = Servidor(db)

    servidor.iniciar()

    if servidor.server_socket:
        servidor.escuchar()