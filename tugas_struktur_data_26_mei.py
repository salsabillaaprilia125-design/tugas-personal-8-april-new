
stack = []

jumlah = int(input("Masukkan jumlah buku: "))

for i in range(jumlah):
    judul = input("Masukkan judul buku: ")
    stack.append(judul)

print("\nIsi Stack:")
for buku in reversed(stack):
    print(buku)

buku_diambil = stack.pop()

print("\nBuku yang diambil:", buku_diambil)

print("\nIsi Stack setelah pop:")
for buku in reversed(stack):
    print(buku)