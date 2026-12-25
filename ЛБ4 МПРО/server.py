
import socket

HOST = "127.0.0.1"
PORT = 50007

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print(f"Сервер запущено на {HOST}:{PORT}")
conn, addr = server.accept()
print(f"Клієнт: {addr}")

with conn:
    while True:
        data = conn.recv(1024)
        if not data: break
        print("Отримано:", data.decode("utf-8"))
        conn.sendall(data)

server.close()
