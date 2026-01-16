import socket

IP_SERVIDOR = "localhost"
PORTA_SERVIDOR = 5000

def main():
    socket_udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    while True:
        mensagem = input("Digite uma mensagem: ")
        socket_udp.sendto(mensagem.encode(), (IP_SERVIDOR, PORTA_SERVIDOR))

if _name_ == "_main_":
    main()
