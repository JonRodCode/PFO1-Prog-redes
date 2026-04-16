import socket

class Cliente:
    def __init__(self, host="localhost", puerto=5000):
        self.host = host
        self.puerto = puerto
        self.client_socket = None

# Configuracion y coneccion del socket cliente con el servidor
    def conectar(self):
        try:
            self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.client_socket.connect((self.host, self.puerto))
            print(f"[CLIENTE] Conectado a {self.host}:{self.puerto}")
        except OSError as e:
            print(f"[ERROR CLIENTE] No se pudo conectar: {e}")
            self.client_socket = None

# Comunicacion con el servidor, envio de mensaje y recepcion de respuesta
    def comunicarseConServidor(self, mensaje):
        try:
            self.client_socket.send(mensaje.encode())
            respuesta = self.client_socket.recv(1024).decode()
            print(f"[SERVIDOR] {respuesta}")
        except OSError as e:
            print(f"[ERROR CLIENTE] Error enviando/recibiendo: {e}")

    def ejecutar(self):
        self.conectar()
        if not self.client_socket:
            return
        try:
            while True:
                mensaje = input("Ingrese un mensaje ('éxito' para salir): ")
                if mensaje.lower() == "éxito":
                    print("[CLIENTE] Cerrando conexión...")
                    break
                self.comunicarseConServidor(mensaje)

        except KeyboardInterrupt:
            print("\n[CLIENTE] Interrupción del usuario")

        finally:
            self.client_socket.close()