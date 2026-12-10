import socket

from NetworkManager import NetworkManager
from SecurityManager import SecurityManager


class Server:
    def __init__(self, ip: str, port: int, cert_path: str, key_path: str, password: str = None):
        if not password:
            raise Exception("password for connection are needed")
        self.__password = password
        self.net_manager = None
        self.ip = ip
        self.port = port
        self.cert_path = cert_path
        self.key_path = key_path
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    def start_connection(self) -> socket.socket:
        print("[+] start listening to req")
        self.sock.bind((self.ip, self.port))
        self.sock.listen(4)

        client_sock, addrs = self.sock.accept()
        print(f"[+] accept client from {addrs}")
        return client_sock

    def start(self) -> bool:
        try:
            sock = self.start_connection()
            self.net_manager = NetworkManager(SecurityManager.secure_server_pack(sock, self.cert_path, self.key_path))
        except socket.error as e:
            print(f"[ERROR] {e}")
            return False

        password_client = (self.net_manager.receive_pack()).decode()
        print(f"[+] server: password from client {password_client}")
        if password_client != self.__password:
            self.net_manager.close()
            print("[!] close connection Auth fault")
            return False

        self.net_manager.send_data("OK".encode())
        return True


if __name__ == '__main__':
    server = Server("127.0.0.1",
                    12345,
                    r"C:\Users\USER\PycharmProjects\remoteAccess\certs\cert.pem",
                    r"C:\Users\USER\PycharmProjects\remoteAccess\certs\key.pem",
                    "123456AbC")

    server.start()