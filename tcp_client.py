import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = socket.gethostname()

port = 8800

client_socket.connect((host, port))

message = client_socket.recv(2048)

client_socket.close()

print(message.decode('ascii'))

