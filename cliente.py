import socket

IP_SERVIDOR = "localhost"
PORTA_SERVIDOR = 5000
TIMEOUT = 3.0

def gerar_checksum(mensagem):
    return sum(ord(char) for char in mensagem) % 256

def main():
    socket_udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    socket_udp.settimeout(TIMEOUT)

    numero_seq = 0

    while True:
        texto = input("Digite uma mensagem: ")

        checksum = gerar_checksum(texto)
        pacote = f"{numero_seq}|{checksum}|0|{texto}"

        while True:
            socket_udp.sendto(pacote.encode(), (IP_SERVIDOR, PORTA_SERVIDOR))

            try:
                resposta, _ = socket_udp.recvfrom(1024)
                ack = resposta.decode()

                if ack == f"ACK|{numero_seq}":
                    numero_seq = 1 - numero_seq
                    break
            except socket.timeout:
                print("Timeout! Reenviando pacote...")

if _name_ == "_main_":
    main()