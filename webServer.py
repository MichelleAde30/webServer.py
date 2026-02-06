def webServer(port=13331):
  serverSocket = socket(AF_INET, SOCK_STREAM)
  serverSocket.bind(("", port))
  serverSocket.listen(1)

  while True:
    print('Ready to serve...')
    connectionSocket, addr = serverSocket.accept()

    try:
      message = connectionSocket.recv(1024).decode()
      filename = message.split()[1]

      f = open(filename[1:], "rb")
      file_bytes = f.read()
      f.close()

      outputdata = b"HTTP/1.1 200 OK\r\n"
      outputdata += b"Server: SimplePythonServer\r\n"
      outputdata += b"Content-Type: text/html; charset=UTF-8\r\n"
      outputdata += b"Content-Length: " + str(len(file_bytes)).encode() + b"\r\n"
      outputdata += b"Connection: close\r\n\r\n"
      outputdata += file_bytes

      connectionSocket.send(outputdata)

    except:
      body = b"<html><body><h1>404 Not Found</h1></body></html>"
      outputdata = b"HTTP/1.1 404 Not Found\r\n"
      outputdata += b"Server: SimplePythonServer\r\n"
      outputdata += b"Content-Type: text/html; charset=UTF-8\r\n"
      outputdata += b"Content-Length: " + str(len(body)).encode() + b"\r\n"
      outputdata += b"Connection: close\r\n\r\n"
      outputdata += body

      connectionSocket.send(outputdata)

    finally:
      connectionSocket.close()


if __name__ == "__main__":
  webServer(13331)
