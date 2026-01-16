import socket
import time

PORTA_SERVIDOR = 5000

def gerar_checksum(data):
    return sum(ord(char) for char in data) % 256

def main():
    socket_udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    socket_udp.bind(("", PORTA_SERVIDOR))

    print(f"SERVIDOR RD3 RODANDO NA PORTA {PORTA_SERVIDOR}🚀")
    
    sequencia_esperada = 0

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

            if checksum_recebido != checksum_calculado:
                print(f"[SERVIDOR] PACOTE CORROMPIDO!\nCalculado={checksum_calculado} | Recebido={checksum_recebido}")
                print("[SERVIDOR] Ignorar pacote: ACK não enviado!🚫")
                continue
            
            if flag_atraso == 1:
                print("[SERVIDOR] Atraso artificial aplicado. Aguardando 5s...⏱️")
                time.sleep(5)

            if sequencia_recebida == sequencia_esperada:
                print(f"[SERVIDOR] Pacote correto (Sequência={sequencia_recebida}).✅")
                print(f"[SERVIDOR] Processando dados: {dados}⚙️")

                ack = f"ACK|{sequencia_esperada}"
                socket_udp.sendto(ack.encode(), endereco_cliente)
                print(f"[SERVIDOR] ACK enviado: {ack}📤")
            
                sequencia_esperada = 1 - sequencia_esperada
            
            else:
                print(f"[SERVIDOR] Pacote duplicado detectado⚠️\nEsperado={sequencia_esperada} | Recebido={sequencia_recebida}.")
                print("[SERVIDOR] Reenviando ACK do último pacote válido.🔁")

                ack_envio = f"ACK|{sequencia_recebida}"
                socket_udp.sendto(ack_envio.encode(), endereco_cliente)

        except Exception as erro:
            print(f"[SERVIDOR] Erro: {erro}")

if __name__ == "__main__":
    main()