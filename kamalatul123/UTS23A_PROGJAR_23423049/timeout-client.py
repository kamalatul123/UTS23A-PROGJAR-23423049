import socket

HOST = "10.255.255.1"   
PORT = 5050

try:
    client = socket.create_connection((HOST, PORT), timeout=3)
    print("Berhasil terhubung ke server.")

    client.settimeout(2)
    client.sendall(b"Halo server!")

    try:
        data = client.recv(1024)
        print("Balasan:", data.decode())
    except socket.timeout:
        print("Koneksi timeout!")

except socket.timeout:
    print("Koneksi timeout!")
