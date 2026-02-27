#!/bin/python3

import socket

# Create socket TCP
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to the server
client_socket.connect(('127.0.0.1', 65432))

# Send data to the server
client_socket.sendall("Hello Server!".encode())

# Receive a response from the server
data = client_socket.recv(1024).decode()
print(f"Receive from the server: {data}")

# Close connection
client_socket.close()
