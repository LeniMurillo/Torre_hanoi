import random
import time
import os


def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')


def mostrar_torres(varillas):
    for nivel in range(n-1, -1, -1):
        linea = ""
        for v in ['A', 'B', 'C']:
            if nivel < len(varillas[v]):
                disco = varillas[v][nivel]
                linea += f" {disco:^5} "
            else:
                linea += "  |   "
        print(linea)
    print("  A     B     C ")
    print("-" * 20)
    time.sleep(0.6)  


def selection_sort(arr):
    for i in range(len(arr)):
        min_idx = i
        for j in range(i+1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]


def hanoi(n, origen, destino, auxiliar, varillas):
    if n == 1:
        disco = varillas[origen].pop()
        varillas[destino].append(disco)
        limpiar_pantalla()
        mostrar_torres(varillas)
    else:
        hanoi(n-1, origen, auxiliar, destino, varillas)
        disco = varillas[origen].pop()
        varillas[destino].append(disco)
        limpiar_pantalla()
        mostrar_torres(varillas)
        hanoi(n-1, auxiliar, destino, origen, varillas)


n = 5
discos = list(range(1, n+1))


random.shuffle(discos)
print("Discos desordenados:", discos)
time.sleep(1)


selection_sort(discos)
print("Discos ordenados:", discos)
time.sleep(1)


varillas = {'A': discos[::-1], 'B': [], 'C': []}  


limpiar_pantalla()
mostrar_torres(varillas)


hanoi(n, 'A', 'C', 'B', varillas)

print("Torre de HANOI completada")
