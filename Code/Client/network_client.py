import socket
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

def nhan():
    try:
        while True:
            data = client.recv(1024)
            if not data:
                break
            print("\nServer:", data.decode("utf-8"))
    except OSError:
        pass
    print("Đã ngắt kết nối")

try:
    client.connect(("127.0.0.1", 5000))
    print("Đã kết nối tới server")

    t = threading.Thread(target=nhan)
    t.start()

    while True:
        tin = input("Bạn: ")
        if tin == "exit":
            break
        if tin != "":
            client.sendall(tin.encode("utf-8"))

    client.shutdown(socket.SHUT_RDWR)
    t.join()
except ConnectionRefusedError:
    print("Không kết nối được, server chưa bật")
except OSError:
    print("Mất kết nối")

client.close()