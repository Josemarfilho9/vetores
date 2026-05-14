vetor = [0] * 6
for i in range(6):
    vetor[i] = int(input("Digite um numero: "))

pares = 0
impares = 0

for i in range(6):
    numero = vetor[i]
    if numero % 2 == 0:
        pares = pares + 1
    else:
        impares = impares + 1

print("Pares:", pares)
print("Impares:", impares)