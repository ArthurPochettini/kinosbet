import random
import time

print("KinosBet")

nome = input("Digite Seu Nome: ")

while True:
        carteira = float(input("Depósito Minimo R$50,00: "))
        if carteira > 0:
            break
        else:
            print("Deposite um valor maior que 0")
print(f"Saldo: R$ {carteira:.2f}")

while carteira > 0:
    print("Nova Rodada")
    print(f"Saldo: R$ {carteira:.2f}")

    while True:
        aposta = float(input("Qual valor da aposta? "))
        if aposta <= 0:
          print("Aposta Minima R$1,00")
        elif aposta > carteira:
              print("Saldo Insuficiente")
        else:
            break
          
    aposta_vermelho = "Vermelho"
    aposta_preto = "Preto"   
    
    print(f"Escolha uma cor: 1 - {aposta_vermelho} ou 2 - {aposta_preto}")
    
    while True:
            escolha = input("Qual sua aposta (Digite 1 ou 2)")
            if escolha == '1':
              apostas = aposta_vermelho
              break
            elif escolha == '2':
              apostas = aposta_preto
              break
            else:
              print("Opção errada, Digite 1 ou 2")
    
    print(f"Voce apostou R$ {aposta:.2f} no {apostas}")
    print("A roleta esta girando")
    time.sleep(2)
    
    vencedor = random.choice([aposta_vermelho, aposta_preto])
    
    print(f"A roleta parou na cor {vencedor}!")

    if apostas == vencedor:
        carteira += aposta
        print(f'Voce ganhou R$ {aposta:.2f}')
    else:
        carteira -= aposta
        print(f"Voce Perdeu R$ {aposta:.2f}")

    print(f'Seu saldo é R$ {carteira:.2f}')


    if carteira <= 0:
        print("Sem saldo")
        break

    while True:
        continuar = input('Quer apostar denovo? (S/N)').strip().upper()

        if continuar == "N":
            break
        elif continuar == "S":
            break
        else:
            print("Resposta invalida, digite 'S' para Sim ou 'N' para Não")

        if continuar == 'N':
            break


        