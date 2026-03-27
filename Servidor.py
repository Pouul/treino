import socket #importa modulo socket
 
TCP_IP = '192.168.116.81' # endereço IP do servidor 
TCP_PORTA = 10438     # porta disponibilizada pelo servidor
TAMANHO_BUFFER = 1024     # definição do tamanho do buffer
 
# Criação de socket TCP
# SOCK_STREAM, indica que será TCP.
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# IP e porta que o servidor deve aguardar a conexão
servidor.bind((TCP_IP, TCP_PORTA))

#Define o limite de conexões. 
servidor.listen(1)

print("Servidor dispoivel na porta 5005 e escutando.....") 

# Aceita conexão 
conn, addr = servidor.accept()
print ('Endereço conectado:', addr)
try:
    while 1:
        #dados retidados da mensagem recebida
        data = conn.recv(TAMANHO_BUFFER)

        if not data: # Se o cliente fechar a conexão, data virá vazio
            break

        mensagem_recebida = data.decode('utf-8')

        print(f"Cliente disse: {mensagem_recebida}")

        if mensagem_recebida.upper() == "QUIT":
            print("Cliente solicitou encerrar.")
            break

        MENSAGEM = input("Digite sua mensagem para o Cliente: ")
        # Envia a resposta em maiúsculo e codificada
        conn.send(MENSAGEM.upper().encode('utf-8'))

        if MENSAGEM.upper() == "QUIT":
            break
            
        

        
finally:
    print("Fechando conexões...")
    conn.close()
    servidor.close()
    