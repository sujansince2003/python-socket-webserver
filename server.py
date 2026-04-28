import socket

# defining the ip and communication protocol
socket_server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# changing the default behaviour of socket at kernel level

socket_server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
# socket_server.setblocking(
#     False
# )  # just doing this wont fix. it will never block the execution but throws BlockingIOError beacuse it try to get request from .accept() but since queue is emty initially we get BlockingIOError: [Errno 35] Resource temporarily unavailable to fix this we use While loop with try except
PORT = 8000
HOST = "0.0.0.0"
# binding the socket server for ip and port
socket_server.bind((HOST, PORT))


socket_server.listen(3)
print(f"listening to {PORT}")


# accepting the connection request from queue
while True:
    client_socket, client_address = socket_server.accept()
    req_data = client_socket.recv(1500).decode()
    # print(req_data)
    headers_data = req_data.split("\n")[0]
    # print(headers_data[0])
    method_type = headers_data.split(" ")[0]
    path_url = headers_data.split()[1]
    print(path_url)

    if method_type == "GET":
        if path_url == "/":
            file_input = open("index.html")
            content_data = file_input.read()
            file_input.close()
            response_object = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type:text/html\r\n"
                f"Content-Length:{len(content_data.encode())}\r\n"
                "Connection:close\r\n"
                "\r\n"
            )

        elif path_url == "/about":
            file_input = open("about.html")
            content_data = file_input.read()
            file_input.close()
            response_object = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type:text/html\r\n"
                f"Content-Length:{len(content_data.encode())}\r\n"
                "Connection:close\r\n"
                "\r\n"
            )
        elif path_url == "/user":
            file_input = open("userdata.json")
            content_data = file_input.read()
            file_input.close()
            response_object = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type:text/html\r\n"
                f"Content-Length:{len(content_data.encode())}\r\n"
                "Connection:close\r\n"
                "\r\n"
            )
        else:
            file_input = open("no-route.json")
            content_data = file_input.read()
            file_input.close()
            response_object = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type:text/html\r\n"
                f"Content-Length:{len(content_data.encode())}\r\n"
                "Connection:close\r\n"
                "\r\n"
            )
        client_socket.sendall(response_object.encode() + content_data.encode())
        client_socket.close()
