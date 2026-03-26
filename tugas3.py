# 1. Deklarasi Variable dan Tipe Data
merek = "Iphone"
jumlah = 10
harga = 14.5
is_ponsel = True
seri_hp = ["Iphone 17", "Iphone 16", "Iphone 15", "Iphone 14"]

print("=== Deklarasi Variabel & Tipe Data ===")
print("Merek:", merek)
print("Jumlah:", jumlah)
print("Harga:", harga)
print("Ponsel:", is_ponsel)
print("Seri HP:", seri_hp)

# 2. Manipulasi String
print("\n=== Manipulasi String ===")
teks1 = "Halo"
teks2 = "Semuanya!"

# penggabungan
gabungan = teks1 + "" + teks2
print("Gabungan: ", gabungan)

# hitung panjang string
print("Panjang: ", len(gabungan))

# mengubah huruf menjadi besar/kecil
print("Upper:", gabungan.upper())
print("Lower:", gabungan.lower())

# 3. Operasi matematika sederhana
print("\n=== Operasi Matematika ===")
a = 10
b = 3

print("Penjumlahan:", a + b)
print("Pengurangan:", a - b)
print("Perkalian:", a * b)
print("Pembagian:", a / b)
print("Pembagian Bulat:", a // b)
print("Modulus:", a % b)

# 4. List dan Akses Elemen
print("\n=== List ===")
sayur = ["bayem", "wortel", "buncis", "kangkung"]

print("List awal:", sayur)

# akses elemen
print("Buah pertama:", sayur[0])
print("Buah terakhir:", sayur[-1])

# tambah item
sayur.append("labu")
print("Setelah append:", sayur)

# hapus item
sayur.remove("wortel")
print("Setelah remove:", sayur)


# 5. input dari User
print("\n=== Input User ===")
merek = input("Masukkan merek: ")
harga = input("Masukkan harga: ")

print(f"Pencarian kamu adalah {merek} dengan budget {harga}.")