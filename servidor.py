import socket

PORTA_SERVIDOR = 5000

def main():
    socket_udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    socket_udp.bind(("", PORTA_SERVIDOR))

    print(f"SERVIDOR RD3 RODANDO NA PORTA {PORTA_SERVIDOR}🚀")
    
    while True:
        pacote_recebido, endereco_cliente = socket_udp.recvfrom(1024)
        print(f"[SERVIDOR] Dados brutos recebidos de {endereco_cliente}")

if __name__ == "__main__":
    main()