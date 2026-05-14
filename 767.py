vetor = [0] * 5
for i in range(5):
    vetor[i] = float(input("Numero: "))

maior = max(vetor)
menor = min(vetor)
media = (maior + menor) / 2

print(media)