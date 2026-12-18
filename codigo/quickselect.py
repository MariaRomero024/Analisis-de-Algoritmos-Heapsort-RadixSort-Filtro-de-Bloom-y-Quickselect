def partition(arr, lo, hi):
    pivote = arr[hi]
    i = lo
    for j in range(lo, hi):
        if arr[j] < pivote:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
    arr[i], arr[hi] = arr[hi], arr[i]
    return i

def quickselect(arr, lo, hi, k):
    if lo == hi:
        return arr[lo]
    p = partition(arr, lo, hi)
    if k == p:
        return arr[p]
    elif k < p:
        return quickselect(arr, lo, p - 1, k)
    else:
        return quickselect(arr, p + 1, hi, k)

datos = [7, 2, 1, 6, 8, 5, 3, 4]
# 3.º más pequeño -> k = 2
print(quickselect(datos, 0, len(datos) - 1, 2))
