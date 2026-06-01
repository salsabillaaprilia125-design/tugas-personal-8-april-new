

from collections import deque

queue = deque()

jumlah = int(input())

for i in range(jumlah):
    nama = input()
    queue.append(nama)

pelanggan_dilayani = queue.popleft()

print("Pelanggan dilayani:", pelanggan_dilayani)

print("\nSisa antrean:")
for pelanggan in queue:
    print(pelanggan)