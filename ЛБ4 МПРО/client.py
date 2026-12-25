
import socket

HOST = "127.0.0.1"
PORT = 50007

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

print("Підключено до сервера")
print("Введіть повідомлення (exit для виходу)")

while True:
    message = input("Ви: ")
    if message.lower() == "exit":
        break
    client.sendall(message.encode("utf-8"))
    data = client.recv(1024)
    print("Сервер:", data.decode("utf-8"))

client.close()
