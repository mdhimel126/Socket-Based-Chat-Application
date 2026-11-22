import socket

host='127.0.0.1'
port=12345

client_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

print(f"Trying to connect...")
client_socket.connect((host,port))

welcome_message=client_socket.recv(1024).decode('utf-8')
print(f"Message From server {welcome_message}")

client_socket.close()