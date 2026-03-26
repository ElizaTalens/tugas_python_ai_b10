# 1. LIST – akses & manipulasi
print("=== LIST ===")
data = ["apel", 10, 3.5, "jeruk", 20, "mangga"]

print("List awal:", data)

# elemen pertama & terakhir
print("Pertama:", data[0])
print("Terakhir:", data[-1])

# slicing
print("Slicing [1:5]:", data[1:5])
print("Slicing [::2]:", data[::2])

# manipulasi
data.append("pisang")
print("Setelah append:", data)

data.insert(1, "anggur")
print("Setelah insert:", data)

data.extend([100, "melon"])
print("Setelah extend:", data)

data.pop()
print("Setelah pop:", data)

data.remove("apel")
print("Setelah remove:", data)


# 2. TUPLE – immutability & unpacking
print("\n=== TUPLE ===")
tpl = ("A", "B", "C", "D", "E")

print("Tuple:", tpl)
print("Panjang:", len(tpl))
print("Index ke-2:", tpl[2])

# unpacking
a, b, c, *rest = tpl
print("Unpacking:", a, b, c)
print("Sisa:", rest)


# 3. SET – operasi himpunan
print("\n=== SET ===")
set1 = {1, 2, 3, 4, 4, 5}
set2 = {3, 4, 5, 6, 7}

print("Set1:", set1)
print("Set2:", set2)

print("Union:", set1 | set2)
print("Intersection:", set1 & set2)
print("Difference:", set1 - set2)
print("Symmetric Difference:", set1 ^ set2)


# 4. DICTIONARY
print("\n=== DICTIONARY ===")
mahasiswa = {
    "nama": "Fauzan",
    "nim": "123456",
    "angkatan": 2023,
    "kota": "Malang"
}

print("Data awal:", mahasiswa)

# tambah key
mahasiswa["prodi"] = "Informatika"

# ubah nilai
mahasiswa["kota"] = "Surabaya"

# hapus key
del mahasiswa["angkatan"]

print("Setelah perubahan:", mahasiswa)

print("Keys:", mahasiswa.keys())
print("Values:", mahasiswa.values())
print("Items:", mahasiswa.items())

# iterasi
for k, v in mahasiswa.items():
    print(k, ":", v)


# 5. NESTED STRUCTURES
print("\n=== NESTED STRUCTURES ===")
buku = [
    {"judul": "AI Basics", "penulis": "Andi", "tahun": 2020},
    {"judul": "Python 101", "penulis": "Budi", "tahun": 2018},
    {"judul": "Data Science", "penulis": "Cici", "tahun": 2022},
    {"judul": "Machine Learning", "penulis": "Dedi", "tahun": 2021}
]

# cetak semua judul
print("Daftar judul:")
for b in buku:
    print("-", b["judul"])

# filter buku >= 2020
filtered = [b for b in buku if b["tahun"] >= 2020]
print("Buku >= 2020:", filtered)


# 6. COMPREHENSION
print("\n=== COMPREHENSION ===")

# list comprehension
angka = list(range(1, 21))
genap = [x for x in angka if x % 2 == 0]
kuadrat = [x**2 for x in angka]

print("Genap:", genap)
print("Kuadrat:", kuadrat)

# dict comprehension
mapping = {x: "genap" if x % 2 == 0 else "ganjil" for x in range(1, 11)}
print("Mapping:", mapping)

# set comprehension
kalimat = "Belajar Python Itu Menyenangkan"
huruf_unik = {c.lower() for c in kalimat if c.isalpha()}
print("Huruf unik:", huruf_unik)


# 7. KEANGGOTAAN & PENCARIAN
print("\n=== KEANGGOTAAN ===")

# cek in
print("apel ada di list?", "apel" in data)
print("3 ada di set?", 3 in set1)

# cari posisi
if "jeruk" in data:
    print("Index jeruk:", data.index("jeruk"))
else:
    print("jeruk tidak ditemukan")