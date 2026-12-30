import network_client

def hien_tin(tin):
    print("\rServer: " + tin + "\nBạn: ", end="", flush=True)

try:
    network_client.ket_noi("127.0.0.1", 5000, hien_tin)
    print("Đã kết nối tới server")

    while True:
        tin = input("\rBạn: ")
        if tin.strip().lower() == "exit":
            break
        if tin != "":
            network_client.gui(tin)

    network_client.ngat_ket_noi()
except ConnectionRefusedError:
    print("Không kết nối được, server chưa bật")
except OSError:
    print("Mất kết nối")