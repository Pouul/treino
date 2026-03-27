import socket #importa modulo socket

TCP_IP = '192.168.116.81' # endereço IP do servidor 
TCP_PORTA = 10438     # porta disponibilizada pelo servidor
TAMANHO_BUFFER = 1024

# Criação de socket TCP do cliente
cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# Conecta ao servidor em IP e porta especifica 
cliente.connect((TCP_IP, TCP_PORTA))
try:
    while 1:
        MENSAGEM = input("Digite sua mensagem para o servidor: ")
        if MENSAGEM.upper() == "QUIT":
            break
        
        # envia mensagem para servidor 
        cliente.send(MENSAGEM.encode('UTF-8'))

        # recebe dados do servidor 
        data, addr = cliente.recvfrom(1024)

        # imprime dados recebidos do servidor
        print ("received data:", data)
        if data.upper() == "QUIT":
            break


finally:
    # fecha conexão com servidor
    cliente.close()
    print("Conexão encerrada.")

