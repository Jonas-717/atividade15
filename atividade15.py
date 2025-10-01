# Dada a tupla (10, 20, 30, 40, 50), mostre:
# O primeiro elemento
# O último elemento
# A soma de todos os elementos

numeros = (10, 20, 30, 40, 50)
print(numeros[0],"e", numeros[4])

soma = numeros[0] + numeros[1] + numeros[2] + numeros[3] + numeros[4]
print("a soma dos números é: ", soma)
print("a soma dos números é: ", sum(numeros))