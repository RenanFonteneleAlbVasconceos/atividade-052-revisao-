# Peça a quantidade q (q>0). Leia q inteiros e armazene em uma lista.
# Exiba: maior, menor, média com 2 casas, quantos pares e quantos ímpares.
# Ex.: [5, 2, 9, 2] → maior=9, menor=2, média=4.50, pares=2, ímpares=2.

lista = []
impares = []
pares = []
quant = int(input("Quantos números a lista abrigará? "))
for n in range(1, quant + 1):
    num = int(input(f"Digite o {n}º numero: "))
    lista.append(num)
    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)
#=============================================================================================================================
maior = max(lista)
menor = min(lista)
media = sum(lista)/len(lista)
#=============================================================================================================================
print(f"maior={maior}, menor={menor}, média={media}, numero de pares={(len(pares))}, numero de impares={(len(impares))}")





