vetor = [0] * 10
quadrados = [0] * 10

for i in range(10):
    vetor[i] = int(input("Numero: "))
    quadrados[i] = vetor[i] * vetor[i]

print(vetor)
print(quadrados)