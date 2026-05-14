notas = [0] * 15
soma = 0

for i in range(15):
    notas[i] = float(input("Nota: "))
    soma = soma + notas[i]

media = soma / 15
print("Media final:", media)