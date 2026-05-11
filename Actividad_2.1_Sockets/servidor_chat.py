import socket
import threading
from datetime import datetime

HOST = '127.0.0.1'
PORT = 65432 # Puerto base indicado en el material

clientes = []

def manejar_cliente(conn, addr):
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Nueva conexión de {addr}")
    clientes.append(conn)
    
    while True:
        try:
            # recv() es bloqueante, espera el mensaje de este cliente específico
            data = conn.recv(1024).decode('utf-8')
            if not data or data.strip().upper() == 'SALIR':
                break
            
            mensaje_log = f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {addr[0]}:{addr[1]} -> '{data}'"
            print(mensaje_log)
            
            # Broadcast a los demás clientes conectados
            for c in clientes:
                if c != conn:
                    try:
                        c.sendall(data.encode('utf-8'))
                    except:
                        clientes.remove(c)
        except ConnectionResetError:
            break

    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Desconexión limpia de {addr}")
    if conn in clientes:
        clientes.remove(conn)
    conn.close()

def iniciar_servidor():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"Servidor TCP de chat escuchando en {HOST}:{PORT}")
        while True:
            conn, addr = s.accept()
            hilo = threading.Thread(target=manejar_cliente, args=(conn, addr))
            hilo.start()

if __name__ == "__main__":
    iniciar_servidor()