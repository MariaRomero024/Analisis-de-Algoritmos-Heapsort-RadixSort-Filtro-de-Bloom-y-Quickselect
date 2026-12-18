def heapify(arr, n, i):
    # Max-heap del subárbol con raíz en i (tamaño n)
    mayor = i
    izq = 2 * i + 1
    der = 2 * i + 2
    if izq < n and arr[izq] > arr[mayor]:
        mayor = izq
    if der < n and arr[der] > arr[mayor]:
        mayor = der
    if mayor != i:
        arr[i], arr[mayor] = arr[mayor], arr[i]
        heapify(arr, n, mayor)

def heapsort(arr):
    n = len(arr)
    # 1) Construir el max-heap (último padre → raíz)
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)
    # 2) Mover la raíz al final y reducir el heap
    for fin in range(n - 1, 0, -1):
        arr[0], arr[fin] = arr[fin], arr[0]
        heapify(arr, fin, 0)

datos = [4, 10, 3, 5, 1]
heapsort(datos)
print(datos)
