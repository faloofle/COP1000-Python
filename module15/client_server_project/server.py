import socket
import threading
import sys

def handle_client(client_socket, client_address):
    # Extract IP and Port from address
    client_ip, client_port = client_address
    # Display connection details and active connections count
    # active_count() includes the main thread, so active client connections = active_count() - 1
    active_connections = threading.active_count() - 1
    print(f"\nClient connected from: {client_ip}:{client_port}")
    print(f"Active Connections: {active_connections}")

    while True:
        try:
            data = client_socket.recv(1024)
            if not data:
                break

            message = data.decode().strip()
            if message.lower() == 'quit':
                break

            print(f"Received from {client_ip}:{client_port}: {message}")
            client_socket.sendall(f"Message received: {message}".encode())
        except ConnectionResetError:
            print(f"\n[-] Connection with {client_ip}:{client_port} was unexpectedly closed by the client.")
            break
        except Exception as e:
            print(f"\n[-] Error handling data from {client_ip}:{client_port}: {e}")
            break

    client_socket.close()
    # active_count() - 2 because this thread is about to exit
    remaining_connections = max(0, threading.active_count() - 2)
    print(f"\nClient disconnected: {client_ip}:{client_port}")
    print(f"Active Connections: {remaining_connections}")

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    host = '127.0.0.1'
    port = 5050

    try:
        server.bind((host, port))
    except OSError as e:
        print(f"[-] Error: Port {port} is already in use or unavailable. {e}")
        sys.exit(1)

    server.listen()
    print(f"Server started on {host}:{port}.\nWaiting for connections...")

    while True:
        try:
            client_socket, client_address = server.accept()
            thread = threading.Thread(target=handle_client, args=(client_socket, client_address))
            thread.start()
        except KeyboardInterrupt:
            print("\n[-] Server shutting down.")
            break
        except Exception as e:
            print(f"[-] Error accepting connections: {e}")

if __name__ == '__main__':
    try:
        start_server()
    except KeyboardInterrupt:
        print("\n[-] Server shutting down.")
