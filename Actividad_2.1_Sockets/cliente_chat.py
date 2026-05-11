import socket
import threading

HOST = '127.0.0.1'
PORT = 65432

def recibir_mensajes(sock):
    while True:
        try:
            data = sock.recv(1024).decode('utf-8')
            if not data:
                break
            print(f"\r[Mensaje recibido]: {data}\n> ", end="")
        except:
            print("\nDesconectado del servidor.")
            break

def iniciar_cliente():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.connect((HOST, PORT))
        except ConnectionRefusedError:
            print("El servidor no está disponible.")
            return
        
        # Hilo en segundo plano para escuchar mensajes
        hilo_recepcion = threading.Thread(target=recibir_mensajes, args=(s,))
        hilo_recepcion.daemon = True
        hilo_recepcion.start()
        
        # Bucle principal para enviar
        while True:
            mensaje = input("> ")
            s.sendall(mensaje.encode('utf-8'))
            if mensaje.strip().upper() == 'SALIR':
                break

if __name__ == "__main__":
    iniciar_cliente()