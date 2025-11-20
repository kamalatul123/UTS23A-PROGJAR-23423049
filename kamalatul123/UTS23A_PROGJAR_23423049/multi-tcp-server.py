import socket
import threading

HOST = '0.0.0.0'
PORT = 5050

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []  # menyimpan semua client yang terhubung

print("Chat Server berjalan...")

def handle_client(conn, addr):
    print(f"Client baru terhubung: {addr}")
    clients.append(conn)

    while True:
        try:
            msg = conn.recv(1024)
            if not msg:
                break

            pesan = msg.decode()
            print(f"{addr} : {pesan}")

            # broadcast ke semua client kecuali pengirim
            for c in clients:
                if c != conn:
                    c.sendall(msg)

        except:
            break

    conn.close()
    clients.remove(conn)
    print(f"Client {addr} terputus")

while True:
    conn, addr = server.accept()
    thread = threading.Thread(target=handle_client, args=(conn, addr))
    thread.start()
