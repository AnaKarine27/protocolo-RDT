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
        texto = input("\nDigite a mensagem ou 'sair': ")
        if texto.lower() == 'sair':
            break

        print("\n=== MENU ===")
        print("1. Entrega normal")
        print("2. Corromper dados")
        print("3. Inserir atraso artificial")

        escolha = input("Escolha uma opção: ")

        checksum_envio = gerar_checksum(texto)
        atraso_flag = 0

        if escolha == "2":
            checksum_envio = 999
        elif escolha == "3":
            atraso_flag = 1

        pacote = f"{numero_seq}|{checksum_envio}|{atraso_flag}|{texto}"

        while True:
            print(f"[CLIENTE] Enviando pacote Seq={numero_seq} (Atraso={atraso_flag})")
            socket_udp.sendto(pacote.encode(), (IP_SERVIDOR, PORTA_SERVIDOR))

            try:
                resposta, _ = socket_udp.recvfrom(1024)
                ack_recebido = resposta.decode()
                print(f"[CLIENTE] ACK recebido: {ack_recebido}")

                if ack_recebido == f"ACK|{numero_seq}":
                    print("[CLIENTE] Confirmação recebida. Alternando sequência.✅")
                    numero_seq = 1 - numero_seq
                    break

            except socket.timeout:
                print("[CLIENTE] Timeout! Retransmitindo pacote...")

if __name__ == "__main__":
    main()