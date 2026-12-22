nama = input("Masukkan nama lengkap: ")
nim = input("Masukkan NIM: ")
nilai = float(input("Masukkan nilai akhir: "))
kehadiran = float(input("Masukkan kehadiran (%): "))

# Tugas 1 : if-elif-else -> simpan nilai huruf A /B / C / D 
if nilai >= 85:
    huruf = "A"
elif nilai >= 70:
    huruf = "B"
elif nilai >= 55:
    huruf = "C"
else:
    huruf = "D"

# Tugas 2 : satu if-else dengan operator and
if nilai >= 70 and kehadiran >= 80:
    status = "Lulus"
else:
    status = "Tidak Lulus"
    
# Tugas 3 : tampilkan laporan hasil dengan print()
print("=========HASIL AKADEMIK=========")
print("Nama             :          ", nama.title())
print("NIM              :          ", nim)
print("Nilai Akhir      :          ", nilai)
print("Kehadiran        :          ", kehadiran, "%")
print("Nilai Huruf       :          ", huruf)
print("Status           :          ", status)
print("================================")
