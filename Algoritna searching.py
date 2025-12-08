def binarySearch(arr, target):
    kiri = 0
    kanan = len(arr) - 1

    while kiri <= kanan:
        tengah = (kiri + kanan) // 2 # Mencari indeks tengah
        if arr[tengah] == target:
            return tengah # Data ditemukan, kembalikan indeksnya
        elif arr[tengah] < target:
            kiri = tengah + 1 # Target di paruh kanan
        else:
            kanan = tengah - 1 # Target di paruh kiri
    
    return -1 # Data tidak ditemukan

# Contoh penggunaan
myArray = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
myTarget = 15
hasil = binarySearch(myArray, myTarget)

if hasil != -1:
    print(f"Data {myTarget} ditemukan pada indeks {hasil}") # Output: Data 15 ditemukan pada indeks 7
else:
    print(f"Data {myTarget} tidak ditemukan")
