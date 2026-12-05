import socket
import struct

host='127.0.0.1'
port=12345

client_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
print(f"Trying to connect...")
client_socket.connect((host,port))

welcome_message=client_socket.recv(1024).decode('utf-8')
print(f"Message From server {welcome_message}")

message="Hellow brother, How are you?"
encoded_message=message.encode('utf-8')

length=len(encoded_message)
checksum=sum(encoded_message)%256
header=struct.pack('!I',length)
frame=header+encoded_message+bytes([checksum])

frame_list=list(frame)
frame_list[5]=frame_list[5]^1
frame=bytes(frame_list)

print(f"The message is sending and the size of frame is {len(frame)} byte")
client_socket.send(frame)

client_socket.close()