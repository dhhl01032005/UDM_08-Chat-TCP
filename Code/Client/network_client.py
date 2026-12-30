import socket
import threading

client = None
t = None

def ket_noi(ip, port, khi_nhan):
    global client, t
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((ip, port))
    t = threading.Thread(target=nhan, args=(khi_nhan,))
    t.start()

def nhan(khi_nhan):
    dem = b""
    try:
        while True:
            data = client.recv(1024)
            if not data:
                break
            dem += data
            while b"\n" in dem:
                dong, dem = dem.split(b"\n", 1)
                khi_nhan(dong.decode("utf-8"))
    except OSError:
        pass
    print("Đã ngắt kết nối")

def gui(tin):
    client.sendall((tin + "\n").encode("utf-8"))

def ngat_ket_noi():
    client.shutdown(socket.SHUT_RDWR)
    t.join()
    client.close()