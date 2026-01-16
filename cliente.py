import socket

IP_SERVIDOR = "localhost"
PORTA_SERVIDOR = 5000
TIMEOUT = 3.0

def main():
    socket_udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    socket_udp.settimeout(TIMEOUT)

    numero_seq = 0

    while True:
        mensagem = input("Digite uma mensagem: ")

        pacote = f"{numero_seq}|{mensagem}"
        socket_udp.sendto(pacote.encode(), (IP_SERVIDOR, PORTA_SERVIDOR))

        try:
            resposta, _ = socket_udp.recvfrom(1024)
            print(f"Resposta recebida: {resposta.decode()}")
            numero_seq = 1 - numero_seq
        except socket.timeout:
            print("Timeout ao aguardar resposta")

if _name_ == "_main_":
    main()