nama = input("Masukkan nama lengkap: ")
nim = input("Masukkan NIM: ")

dua_digit = nim[-2:]
angka = int(dua_digit)

print("=============ANALISIS NIM============")
print("Nama             :", nama.title())
print("NIM              :", nim)
print("Dua Digit Akhir  :", dua_digit)

# TODO 1 : if-else untuk ganjil/genap
if angka % 2 == 0:
    print("Jenis Bilangan    : Bilangan Genap")
else:
    print("Jenis Bilangan    : Bilangan Ganjil")

# TODO 2 : if-else untuk angka >= 50
if angka >= 50:
    print("Kategori Angka    : 50 atau lebih")
else:
    print("Kategori Angka    : kurang dari 50")
