nama = input("Masukkan nama : ").strip()
nim = input("Masukkan NIM : ").strip()

print("=============MANIPULASI STRING============")
# 1. Tampilalkan nama dengan huruf kapital semua
print("Nama Kapital :", nama.upper())

# 2. Tampilkan nama dengan Title()
print("Nama Title :", nama.title())

# 3. Hitung panjang nama
print("Panjang nama :", len(nama))

# 4. Tampilkan huruf pertama dan terakhir dari nama
print("Huruf pertama :", nama[0])
print("Huruf terakhir :", nama[-1])

# 5. Ambil dua digit awal dan akhir dari NIM
dua_digit_awal = nim[:2]
dua_digit_akhir = nim[-2:]

# 6. Ulangi NIM sebanyak 2 kali
nim_ulang = nim * 2
print("NIM diulang :", nim_ulang)
print("==========================================")