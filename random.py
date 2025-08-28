import random #importar biblioteca random
numero_oculto = random.randint(1, 20) #intervalo de numeros disponiveis
chute = None

#condições de chute e acerto
#!= significa diferente
while chute != numero_oculto: #while roda o código até a condição de break
  chute = int(input("Tente acertar o número:"))
  if chute == numero_oculto:
    print("Acerto miseravi!")
    break
  else:
    diferenca = abs(numero_oculto - chute) #abs quer dizer valor absoluto
    if diferenca == 1:
      print("Quente! Está muito perto!")
    elif diferenca <= 3: #elif quer dizer que quando a condição anterior não for atendida ele roda essa linha
      print("Morno, está perto!")
    else:
      print("Frio, está longe!")
