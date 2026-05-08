import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
host = socket.gethostname()
port = 8800

server_socket.bind((host, port))

server_socket.listen(2)

while True:
    client_socket, address = server_socket.accept()
    
    print("recieved connection from %s : " % str(address))
    
    message = 'thanks for connecting to the socket' + "\r\n"
    client_socket.send(message.encode('ascii'))

    client_socket.close()

