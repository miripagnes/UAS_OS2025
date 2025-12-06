def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[0]
    left = [x for x in arr[1:] if x > pivot]     # lebih besar → kiri
    right = [x for x in arr[1:] if x <= pivot]   # lebih kecil → kanan
    return quicksort(left) + [pivot] + quicksort(right)

data = [12, 45, 5, 67, 32, 66, 78, 10, 17, 9]
hasil = quicksort(data)

print("Hasil pengurutan dari besar ke kecil:")
print(hasil)