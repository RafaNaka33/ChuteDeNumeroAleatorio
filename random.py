import random
numero_oculto = random.randint(1, 20)
chute = None

#condições de chute e acerto
while chute != numero_oculto:
  chute = int(input("Tente acertar o número:"))
  if chute == numero_oculto:
    print("Acerto miseravi!")
    break
  else:
    diferenca = abs(numero_oculto - chute)
    if diferenca == 1:
      print("Quente! Está muito perto!")
    elif diferenca <= 3:
      print("Morno, está perto!")
    else:
      print("Frio, está longe!")
