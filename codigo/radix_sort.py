def counting_sort(arr, exp):
    # Orden estable por el dígito exp (1, 10, 100...)
    n = len(arr)
    salida = [0] * n
    conteo = [0] * 10
    for x in arr:
        conteo[(x // exp) % 10] += 1
    for d in range(1, 10):
        conteo[d] += conteo[d - 1]
    for x in reversed(arr):
        d = (x // exp) % 10
        conteo[d] -= 1
        salida[conteo[d]] = x
    return salida

def radix_sort(arr):
    exp = 1
    while max(arr) // exp > 0:
        arr = counting_sort(arr, exp)
        exp *= 10
    return arr

datos = [170, 45, 75, 90, 802, 24, 2, 66]
print(radix_sort(datos))
# [2, 24, 45, 66, 75, 90, 170, 802]
