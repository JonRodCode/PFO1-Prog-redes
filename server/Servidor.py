import errno
import socket

#Definimos una clase para poder encapsular toda la logica del servidor, como atributos usamos los datos necesarios para poder inicializarlo
class Servidor:

    def __init__(self, db, host="localhost", puerto=5000, clientesEnEspera=10):
        self.db = db
        self.host = host
        self.puerto = puerto
        self.clientesEnEspera = clientesEnEspera
        self.server_socket = None

# Inicializamos la configuracion del socket del servidor, lo vinculamos a la direccion y puerto especificados, y comenzamos a escuchar por conexiones entrantes. 
# Si el puerto ya esta en uso, se muestra un mensaje de error.
    def iniciar(self):
        try:
            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.bind((self.host, self.puerto))
            self.server_socket.listen(self.clientesEnEspera)
            print(f"[SERVIDOR] Escuchando en {self.host}:{self.puerto}")

        except OSError as e:
            if e.errno == errno.EADDRINUSE:
                print(f"[ERROR] El puerto {self.puerto} se encuentra ocupado.")
            else:
                print(f"[ERROR SOCKET] {e}")
            self.server_socket = None

# Configuramos la comunicacion con el cliente para que reciba mensajes
    def recibirMensaje(self, client_socket):
        data = client_socket.recv(1024)
        if not data:
            return None

        return data.decode()    
    
# Configuramos la comunicacion con el cliente para que le responda mensajes
    def responderMensaje(self, mensaje, client_socket, client_address):
            try:
                #Guardamos el mensaje en la bse de datos y obtenemos el timestamp
                timestamp = self.db.guardar(mensaje, client_address[0])
                #Respondemos al cliente con el timestamp o un mensaje de error
                if timestamp == 0:
                    respuesta = "DB no accesible."
                elif timestamp == 1:
                    respuesta = "Error al guardar mensaje."
                else:
                    respuesta = f"Mensaje recibido: {timestamp}"

                client_socket.send(respuesta.encode())

            except OSError as e:
                print(f"[ERROR] {respuesta}")

# Cofiguramos la comunicacion total con el cliente, para que reciba mensajes y responda hasta que el cliente se desconecte o ocurra un error.
    def comunicarseConCliente(self, client_socket, client_address):
        print(f"[CONEXIÓN] {client_address}")
        try:
            while True:
                mensaje = self.recibirMensaje(client_socket)
                if mensaje is None:
                    break
                print(f"[RECIBIDO] {mensaje}")
                self.responderMensaje(mensaje, client_socket, client_address)

        except Exception as e:
            print(f"[ERROR] {e}")

        finally:
            client_socket.close()
            print(f"[DESCONECTADO] {client_address}")

    def escuchar(self):
        try:
            while True:
                client_socket, client_address = self.server_socket.accept()
                self.comunicarseConCliente(client_socket, client_address)

        except KeyboardInterrupt:
            print("\n[SERVIDOR] Apagando...")
        finally:
            if self.server_socket:
                self.server_socket.close()
