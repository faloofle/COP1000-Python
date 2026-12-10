import socket
import sys

def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    host = '127.0.0.1'
    port = 5050

    try:
        client.connect((host, port))
        print("Connected to server.\n")
    except ConnectionRefusedError:
        print("[-] Error: Could not connect to the server. Is it running?")
        sys.exit(1)

    while True:
        try:
            # Prompt matching the example client interaction
            message = input("Enter a message: ")
            if not message.strip():
                continue

            client.sendall(message.encode())

            if message.strip().lower() == 'quit':
                print("\nDisconnected from server.")
                break

            response = client.recv(1024)
            if not response:
                print("[-] Server closed the connection.")
                break

            print(f"Server response: {response.decode().strip()}\n")
        except KeyboardInterrupt:
            client.sendall('quit'.encode())
            print("\nDisconnected from server.")
            break
        except Exception as e:
            print(f"[-] Error: {e}")
            break

    client.close()

if __name__ == '__main__':
    start_client()
