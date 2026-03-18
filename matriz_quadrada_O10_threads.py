import random
import threading

M = []
results = []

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
    results.append("[Thread A] diagonal principal: " + str(diag) + " (maior= " + str(maior) + " )")

def soma_diag_sec():
    soma = 0
    for i in range(10):
        soma += M[i][9 - i]
    results.append("[Thread B] soma diagonal secundaria: " + str(soma))

def impares_linhas_pares():
    imp = []
    for i in range(0, 10, 2):
        for v in M[i]:
            if v % 2 == 1:
                imp.append(v)
    results.append("[Thread C] impares em linhas pares:\n" + str(imp))

def pares_colunas_impares():
    pares = []
    for i in range(10):
        for j in range(1, 10, 2):
            v = M[i][j]
            if v % 2 == 0:
                pares.append(v)
    results.append("[Thread D] pares em colunas impares:\n" + str(pares))

def maior_menor():
    maior = M[0][0]
    menor = M[0][0]
    for linha in M:
        for v in linha:
            if v > maior:
                maior = v
            if v < menor:
                menor = v
    results.append("[Thread E] maior: " + str(maior) + " menor: " + str(menor))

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

    print("\n".join(results))

if __name__ == "__main__":
    main()
