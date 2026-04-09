import socket
import threading

# Server IP (use your server device IP)
HOST = '10.100.13.137'
PORT = 12345

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

username = input("Enter your username: ")

# Receive messages
def receive():
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            
            if message == "USERNAME":
                client.send(username.encode('utf-8'))
            else:
                print(message)
                
        except Exception as e:
            print("An error occurred!", e)
            client.close()
            break

# Send messages
def write():
    while True:
        message = input("")
        
        if message.startswith("/msg"):
            client.send(message.encode('utf-8'))
        else:
            client.send(f"{username}: {message}".encode('utf-8'))

# Threads
receive_thread = threading.Thread(target=receive)
receive_thread.start()

write_thread = threading.Thread(target=write)
write_thread.start()