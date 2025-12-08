# Membuat stack kosong
stack = []

# Operasi Push: Menambahkan elemen
stack.append(10)
stack.append(20)
stack.append(30)
print(f"Stack setelah push: {stack}") # Output: [10, 20, 30]

# Operasi Pop: Mengambil dan menghapus elemen teratas
elemen_teratas = stack.pop()
print(f"Elemen yang di-pop: {elemen_teratas}") # Output: 30
print(f"Stack setelah pop: {stack}") # Output: [10, 20]

# Operasi Top (Peek): Melihat elemen teratas tanpa menghapus
if stack: # Cek apakah stack tidak kosong
    print(f"Elemen teratas (peek): {stack[-1]}") # Output: 20
