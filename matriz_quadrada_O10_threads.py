import random
import threading

M = []

def cria_matriz():
    global M
    M = []
    for i in range(10):
        linha = []
        for j in range(10):
            linha.append(random.randint(1, 999))
        M.append(linha)

def imprime_matriz():
    print("Matriz gerada:")
    for linha in M:
        for v in linha:
            print("%3d" % v, end=" ")
        print()
    print()

def diag_principal():
    diag = []
    for i in range(10):
        diag.append(M[i][i])
    maior = diag[0]
    for x in diag:
        if x > maior:
            maior = x
    print("[Thread A] diagonal principal:", diag, "(maior=", maior, ")")

def soma_diag_sec():
    soma = 0
    for i in range(10):
        soma += M[i][9 - i]
    print("[Thread B] soma diagonal secundaria:", soma)

def impares_linhas_pares():
    imp = []
    for i in range(0, 10, 2):
        for v in M[i]:
            if v % 2 == 1:
                imp.append(v)
    print("[Thread C] impares em linhas pares:")
    print(imp)

def pares_colunas_impares():
    pares = []
    for i in range(10):
        for j in range(1, 10, 2):
            v = M[i][j]
            if v % 2 == 0:
                pares.append(v)
    print("[Thread D] pares em colunas impares:")
    print(pares)

def maior_menor():
    maior = M[0][0]
    menor = M[0][0]
    for linha in M:
        for v in linha:
            if v > maior:
                maior = v
            if v < menor:
                menor = v
    print("[Thread E] maior:", maior, "menor:", menor)

def main():
    random.seed()
    cria_matriz()
    imprime_matriz()

    t1 = threading.Thread(target=diag_principal)
    t2 = threading.Thread(target=soma_diag_sec)
    t3 = threading.Thread(target=impares_linhas_pares)
    t4 = threading.Thread(target=pares_colunas_impares)
    t5 = threading.Thread(target=maior_menor)

    t1.start()
    t2.start()
    t3.start()
    t4.start()
    t5.start()

    t1.join()
    t2.join()
    t3.join()
    t4.join()
    t5.join()

if __name__ == "__main__":
    main()
