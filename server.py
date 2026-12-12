import socket
import struct
import threading

host='127.0.0.1'
port =12345

connected_clients=[]
client_names={}

def broadcast_message(message,sender_socket):
    for client in connected_clients:

        if client != sender_socket:
            try:
                client.send(message)
            except:
                connected_clients.remove(client)    

def send_private_message(target_username, message, sender_socket):
    sender_name=client_names.get(sender_socket,"Unknown")                
    for client, name in client_names.items():
        if name== target_username:
            try:
                formatted_msg=f"From {sender_name} : {message}"
                encoded_msg=formatted_msg.encode('utf-8')
                new_length=len(encoded_msg)
                new_header=struct.pack('!I', new_length)
                new_frame= new_header+encoded_msg+bytes([sum(encoded_msg)%256])
                client.send(new_frame)
                return True
            except:
                return False
    return False        

def handle_client(client_socket, client_address):
   print(f"\n Add new Client:{client_address}")
   connected_clients.append(client_socket)

   welcome_message="Welcome, You connected successfully"
   client_socket.send(welcome_message.encode('utf-8'))

   username=client_socket.recv(1024).decode('utf-8')
   client_names[client_socket]=username
   print(f"username: {username}")

   try:
      while True:
         raw_length=client_socket.recv(4)
         if not raw_length:
            break

         message_length=struct.unpack('!I',raw_length)[0]
         received_message=client_socket.recv(message_length).decode('utf-8')
         received_checksum=client_socket.recv(1)[0]
         our_checksum=sum(received_message.encode('utf-8'))%256
         if our_checksum ==received_checksum:
               print("The message is correct")


               if received_message.startswith("/msg"):
                   parts=received_message.split(" ",2)
                   if len(parts)== 3:
                       target_user=parts[1]
                       private_msg=parts[2]
                       success=send_private_message(target_user,private_msg,client_socket)

                       if not success:
                           print(f"User {target_user} not found")
                   else:
                       print("Invalid private message")        
               else:       

                    encoded_msg=received_message.encode('utf-8')
                    new_length=len(encoded_msg)
                    new_header=struct.pack('!I', new_length)
                    new_frame=new_header +encoded_msg +bytes([received_checksum])
                    broadcast_message(new_frame,client_socket)

         else:
               print("!The message is incorrect!")

   except Exception as e:
       print(f"Error with client {client_address}: {e}")           

   finally:
       if client_socket in connected_clients:
           connected_clients.remove(client_socket)    
       if client_socket in client_names:
           del client_names[client_socket]    
       client_socket.close()    
       print(f"Client {client_address} disconnected")       



server_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server_socket.bind((host,port))

server_socket.listen(5)
print(f"Server is on {host}:{port}")


while True:
      client_socket,client_address=server_socket.accept()
      client_thread=threading.Thread(target=handle_client, args=(client_socket,client_address))
      client_thread.start()







   