buah = ["apel"]
print(buah)

buah = ["anggur"]
print(buah)

buah = ["melon"]
print(buah)

buah = ["apel","anggur","melon","rambutan","durian"]
print(buah)

for i in buah:
    print(f"i sekarang jadi {i}")

print("selesai")

#kuadrat
angka = [2, 4, 6, 10, 12]
for i in angka:
    print(f"{i} kuadrat = {i**2}")

#modulus
angka = [1, 2 ,3 ,4, 5, 6, 7, 8, 9, 10]
for i in angka:
    if i % 2 == 0:
        print(f"i sekarang {i}")

#jumlah total
angka = [3, 5, 7, 9]
total = 0

for i in angka:
    total += i

print(f"jumlah total= {total}")

#for
ulangi = 21
for i in range(ulangi):
    print(f"Perulangan ke-{i}")

#while

jawab = 'iya'
hitung = 0 

while(jawab == 'iya'):
    hitung += 1
    jawab = input("ulangi lagi tidak?")
    if jawab == 'tidak':
        break

print(f"total perulangan: {hitung}")