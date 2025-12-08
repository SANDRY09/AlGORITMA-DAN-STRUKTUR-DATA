def shell_sort(arr):
    n = len(arr)
    gap = n // 2  # Mulai dengan celah setengah panjang array

    # Lakukan pengurutan dengan celah yang semakin mengecil
    while gap > 0:
        # Lakukan insertion sort pada elemen-elemen dengan jarak 'gap'
        for i in range(gap, n):
            temp = arr[i]  # Simpan elemen saat ini
            j = i          # Indeks untuk perbandingan ke belakang

            # Geser elemen-elemen sebelumnya yang lebih besar dari 'temp'
            # ke posisi setelahnya
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
            
            # Tempatkan 'temp' pada posisi yang benar
            arr[j] = temp
        
        gap //= 2  # Kurangi celah menjadi setengah

    return arr

# Contoh Penggunaan:
data = [12, 34, 54, 2, 3, 99, 1, 87]
print("Array sebelum diurutkan:", data)
sorted_data = shell_sort(data)
print("Array setelah diurutkan:", sorted_data)

data2 = [64, 34, 25, 12, 22, 11, 90]
print("Array sebelum diurutkan:", data2)
sorted_data2 = shell_sort(data2)
print("Array setelah diurutkan:", sorted_data2)
