import socket
import threading

def terima_pesan(sock):
    while True:
        try:
            data = sock.recv(1024).decode()
            print(f"\n{data}")
        except:
            break

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 5050))

# Jalankan thread untuk menerima pesan
threading.Thread(target=terima_pesan, args=(client,), daemon=True).start()

# Thread utama untuk mengirim pesan
while True:
    msg = input("")
    client.send(msg.encode())
