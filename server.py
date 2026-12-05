import socket;
import struct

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

raw_length=client_socket.recv(4)
if raw_length:

   message_length=struct.unpack('!I',raw_length)[0]
   received_message=client_socket.recv(message_length).decode('utf-8')
   received_checksum=client_socket.recv(1)[0]

   print(f"Received from client")
   print(f"Original message{received_message}")
   print(f"Sending checksum {received_checksum}")

   our_checksum=sum(received_message.encode('utf-8'))%256
   print(f"Our checksum{our_checksum}")

   if our_checksum ==received_checksum:
      print("The message is correct")
   else:
      print("!The message is incorrect!")

client_socket.close()
server_socket.close()