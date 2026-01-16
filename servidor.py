import socket

PORTA_SERVIDOR = 5000

def gerar_checksum(data):
    return sum(ord(char) for char in data) % 256

def main():
    socket_udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    socket_udp.bind(("", PORTA_SERVIDOR))

    print(f"SERVIDOR RD3 RODANDO NA PORTA {PORTA_SERVIDOR}🚀")
    
    while True:
        try:
            pacote_recebido, endereco_cliente = socket_udp.recvfrom(1024)
            pacote_str = pacote_recebido.decode()
        
            try:
                campos = pacote_str.split("|", 3)
                sequencia_recebida = int(campos[0])
                checksum_recebido = int(campos[1])
                flag_atraso = int(campos[2])
                dados = campos[3]
            except ValueError:
                print(f"\n[SERVIDOR] Erro: Formato de pacote inválido! {pacote_str}🚫")
                continue

            checksum_calculado = gerar_checksum(dados)
            print(
                f"\n[SERVIDOR] Recebido -> Seq={sequencia_recebida} | Dados='{dados}' | Checksum={checksum_recebido}📤"
            )

        except Exception as erro:
            print(f"[SERVIDOR] Erro: {erro}")

if __name__ == "__main__":
    main()