import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client.connect(("127.0.0.1", 5000))
    print("Đã kết nối tới server")

    while True:
        tin = input("Bạn: ")
        if tin == "exit":
            break
        if tin == "":
            continue

        client.sendall(tin.encode("utf-8"))
        data = client.recv(1024)
        if not data:
            print("Server đã đóng")
            break
        print("Server:", data.decode("utf-8"))
except ConnectionRefusedError:
    print("Không kết nối được, server chưa bật")

client.close()