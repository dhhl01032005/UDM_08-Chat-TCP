import socket
import threading
import json

HOST = "127.0.0.1"
PORT = 5000
clients = []
lock = threading.Lock()

def xu_ly_client(client_socket, client_address):
    print(f"[KET NOI] Client: {client_address}")
    try:
        while True:
            data = client_socket.recv(1024)
            if not data:
                break
            message = data.decode("utf-8").strip()
            print(f"[TIN NHAN] {client_address}: {message}")
            with lock:
                for client in clients:
                    try:
                        client.sendall((message + "\n").encode("utf-8"))
                    except OSError:
                        pass
    except OSError:
        pass

    finally:
        with lock:
            if client_socket in clients:
                clients.remove(client_socket)
        client_socket.close()
        print(f"[NGAT KET NOI] Client: {client_address}")
        
def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()
    print("================================")
    print("       TCP CHAT SERVER")
    print("================================")
    print(f"Server dang chay tai {HOST}:{PORT}")

    while True:
        client_socket, client_address = server.accept()

        with lock:
            clients.append(client_socket)

        thread = threading.Thread(
            target=xu_ly_client,
            args=(client_socket, client_address)
        )
        thread.start()
if __name__ == "__main__":
    main()
