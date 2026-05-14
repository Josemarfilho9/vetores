vetor = [0] * 8
for i in range(8):
    vetor[i] = int(input("Valor: "))

x = int(input("Indice 1: "))
y = int(input("Indice 2: "))

resultado = vetor[x] + vetor[y]
print(resultado)