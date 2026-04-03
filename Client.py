import socket
import threading

# Get username
username = input("Enter your username: ")

HOST = '127.0.0.1'
PORT = 12345

# Create socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

# Receive messages from server
def receive():
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            if message == "USERNAME":
                client.send(username.encode('utf-8'))
            else:
                print(message)
        except:
            print("Error occurred!")
            client.close()
            break

# Send messages to server
def write():
    while True:
        message = f"{username}: {input('')}"
        client.send(message.encode('utf-8'))

# Threads
receive_thread = threading.Thread(target=receive)
receive_thread.start()

write_thread = threading.Thread(target=write)
write_thread.start()