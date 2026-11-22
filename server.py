import socket;

host='127.0.0.1'
port =12345

server_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server_socket.bind((host,port))

server_socket.listen(5)
print(f"Server is on {host}:{port}")

client_socket,client_address=server_socket.accept()
print(f"Add new client :{client_address}")

welcome_message="Welcome, You connected successfully"
client_socket.send(welcome_message.encode('utf-8'))

client_socket.close()
server_socket.close()