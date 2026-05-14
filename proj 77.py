vetor = [0] * 10
for i in range(10):
    vetor[i] = float(input("Numero: "))

negativos = 0
soma_positivos = 0

for i in range(10):
    valor = vetor[i]
    if valor < 0:
        negativos = negativos + 1
    if valor > 0:
        soma_positivos = soma_positivos + valor

print("Quantidade de negativos:", negativos)
print("Soma de positivos:", soma_positivos)