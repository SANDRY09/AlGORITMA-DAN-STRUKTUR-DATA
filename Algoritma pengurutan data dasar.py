def bubble_sort(arr):
    n = len(arr)
    # Loop untuk semua elemen array
    for i in range(n):
        # Loop untuk perbandingan dan penukaran
        # (n-i-1) karena elemen terakhir sudah terurut di setiap lintasan
        for j in range(0, n-i-1):
            # Tukar jika elemen lebih besar dari yang berikutnya
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j] # Sintaks tukar di Python

# Data contoh
data = [64, 34, 25, 12, 22, 11, 90]
bubble_sort(data)

print("Data terurut menggunakan Bubble Sort:")
print(data) # Output: [11, 12, 22, 25, 34, 64, 90]
