import socket
import struct


class NetworkManager:
    def __init__(self, sock: socket.socket):
        self.sock = sock

    def send_data(self, data: bytes) -> bool:
        try:
            len_prefix = struct.pack('!I', len(data))
            self.sock.sendall(len_prefix + data)
            return True
        except socket.error as e:
            print(f"[ERROR] {e}")
            return False

    def receive_exact(self, num_bytes: int) -> bytes | None:
        buffer = bytearray()
        while len(buffer) < num_bytes:
            chunk = self.sock.recv(num_bytes - len(buffer))
            if not chunk:
                return None
            buffer.extend(chunk)
        return buffer

    def receive_pack(self) -> bytes | None:
        header = self.receive_exact(4)
        if not header:
            return None
        data_len = struct.unpack('!I',header)[0]

        return self.receive_exact(data_len)

    def close(self):
        self.sock.close()