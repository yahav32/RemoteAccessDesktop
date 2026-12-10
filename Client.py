import socket

from NetworkManager import NetworkManager
from SecurityManager import SecurityManager


class Client:
    def __init__(self, port: int, ip: str = "127.0.0.1"):
        self.net_manager = None
        self.ip = ip
        self.port = port
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    def start(self) -> bool:
        try:
            self.sock.connect((self.ip, self.port))
            self.net_manager = NetworkManager(SecurityManager.secure_client_pack(self.sock, self.ip))
        except socket.error as e:
            print(f"[ERROR] {e}")
            return False

        msg = input("Enter password for connection: ")
        self.net_manager.send_data(msg.encode())
        status = (self.net_manager.receive_pack()).decode()
        print(f"[+] client: status {status}")
        if status.upper() != "OK":
            print("[!] close connection Auth fault")
            self.net_manager.close()
            return False

        return True


if __name__ == '__main__':
    client = Client(12345, "127.0.0.1")
    client.start()
