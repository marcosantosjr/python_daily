palavra = input("Digite uma palavra: ")
palavra_reversa = ""

n = len(palavra) - 1

def verifica_palimdromo(p1, p2, n):

    while n >= 0:
        p2 += p1[n]
        n -= 1

    if p1 == p2:
        return True
    else:
        return False

print(verifica_palimdromo(palavra, palavra_reversa, n))