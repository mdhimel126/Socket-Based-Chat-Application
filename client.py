import socket
import struct
import threading

host='127.0.0.1'
port=12345


def receive_message(client_socket):

    while True:
        try:
            raw_length=client_socket.recv(4)
            if not raw_length:
                break
            msg_length=struct.unpack('!I', raw_length)[0]
            received_msg=client_socket.recv(msg_length).decode('utf-8')
            received_checksum=client_socket.recv(1)[0]

            our_checksum=sum(received_msg.encode('utf-8'))%256

            if our_checksum == received_checksum:
                print(f"\n {received_msg}")
            else:
                print("\n Checksum mismatch")

        except:
            break

def main():
    client_socket=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    print(f"Trying to connect...")
    client_socket.connect((host,port))

    welcome_message=client_socket.recv(1024).decode('utf-8')
    print(f"Message From server {welcome_message}")

    username=input("UserName: ")
    client_socket.send(username.encode('utf-8'))


    receive_thread=threading.Thread(target=receive_message, args=(client_socket,))
    receive_thread.daemon=True
    receive_thread.start()

    while True:
        message=input("\n You: ")
        if message.lower()=='exit':
            break

        encoded_msg=message.encode('utf-8')
        length=len(encoded_msg)
        checksum=sum(encoded_msg)%256
        header=struct.pack('!I',length)
        frame=header +encoded_msg +bytes([checksum])

        client_socket.send(frame)

    client_socket.close()    

if __name__ == "__main__":
    main()    



