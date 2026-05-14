vetor = [0] * 5
for i in range(5):
    vetor[i] = int(input(f"Digite o numero {i}: "))

maior = max(vetor)
menor = min(vetor)

print("Maior:", maior)
print("Menor:", menor)