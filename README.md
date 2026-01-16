# Implementação do Protocolo RDT 3.0

Trabalho prático da disciplina **Aplicações em Redes de Computadores**  
Instituto Federal do Maranhão – Campus Timon  

Aluno(a): Ana Karine e Caio Caio Fellipe

Professor: Igo Moura  

---

## Objetivo

Implementar o protocolo **RDT 3.0 (Reliable Data Transfer)**, demonstrando como é possível garantir entrega confiável de dados sobre um canal não confiável, utilizando:

- Stop-and-Wait
- Numeração de pacotes
- Checksum
- ACKs
- Timeout e retransmissão

A comunicação é feita sobre **UDP**, simulando erros, atrasos e comportamento real de redes instáveis.

---

## Estrutura do Projeto

- `cliente.py` → Emissor dos dados (RDT Sender)
- `servidor.py` → Receptor dos dados (RDT Receiver)

---

## Funcionalidades Implementadas

✔ Envio confiável de mensagens  
✔ Detecção de pacotes corrompidos  
✔ Retransmissão automática após timeout  
✔ Detecção de pacotes duplicados  
✔ Simulação de atraso artificial  
✔ Menu interativo obrigatório  

---

## Menu do Cliente

Durante a execução, o cliente apresenta o seguinte menu:

     1. Entrega normal  
     2. Corromper dados  
     3. Inserir atraso artificial  

A opção escolhida define o comportamento do canal na transmissão.

---

## Como Executar

### 1️. Execute o servidor
```bash
python servidor.py
````
### 2️. Em outro terminal, execute o cliente
```bash
python cliente.py
````

---
## Informações Exibidas na Execução

Durante a execução, o sistema exibe:

- Conteúdo do pacote enviado
- Número de sequência
- Checksum calculado e recebido
- Detecção de pacotes corrompidos
- ACKs enviados e recebidos
- Timeout e retransmissões
- Estado atual do protocolo

Essas mensagens permitem observar o funcionamento interno do RDT 3.0 passo a passo.

## Observações Finais

- Implementação baseada no modelo teórico do RDT 3.0
- Não utiliza NAK, apenas ACKs e timeout
- Projeto preparado para apresentação e explicação detalhada