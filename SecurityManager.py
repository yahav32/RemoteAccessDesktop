import socket
import ssl


class SecurityManager:
    @staticmethod
    def secure_server_pack(sock: socket.socket, cert_path: str, key_path: str) -> ssl.SSLSocket:
        if not (cert_path and key_path):
            raise Exception("[ERROR] need to give cert and key path")

        context = ssl.SSLContext(protocol=ssl.PROTOCOL_TLS_SERVER)
        context.load_cert_chain(certfile=cert_path, keyfile=key_path)
        secure_soc = context.wrap_socket(sock=sock, server_side=True)
        return secure_soc

    @staticmethod
    def secure_client_pack(sock: socket.socket, host_ip: str) -> ssl.SSLSocket:
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE

        secure_soc = context.wrap_socket(sock=sock, server_hostname=host_ip)
        return secure_soc
