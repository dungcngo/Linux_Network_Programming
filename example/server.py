#!/bin/python3

import socket

#create socket TCP
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind the socket to the address and port
server_socket.bind(('127.0.0.1', 65432))

# Listen connection
server_socket.listen()

print("Server is listening on port 65432 ...")

# Accept a connection from client
conn, addr = server_socket.accept()
print(f"Connection from {addr}")

# Receive data from client
data = conn.recv(1024).decode()
print(f"Receive from clien: {data}")

# Send a response back to the client
conn.sendall("Hello from server!.".encode())

# Close connection
conn.close()
