# =========================================
# TUGAS 6 - NUMPY, PANDAS, FILE I/O, OOP
# =========================================

import numpy as np
import pandas as pd
import os

# optional seed biar konsisten
np.random.seed(42)


# ========================
# NUMPY – DATA & STATISTIK
# ========================
nilai_array = np.random.randint(50, 100, size=10)

mean_val = np.mean(nilai_array)
median_val = np.median(nilai_array)
std_val = np.std(nilai_array)
min_val = np.min(nilai_array)
max_val = np.max(nilai_array)


# ========================
# PANDAS – DATAFRAME
# ========================
data = {
    "nama": ["Andi", "Budi", "Cici", "Dedi", "Eka"],
    "nim": ["A001", "A002", "A003", "A004", "A005"],
    "nilai": nilai_array[:5]
}

df = pd.DataFrame(data)

# tambah kolom status
df["status"] = df["nilai"].apply(lambda x: "LULUS" if x >= 70 else "TIDAK LULUS")


# ========================
# FILE I/O
# ========================
file_path = "ringkasan_tugas6.txt"

def write_summary():
    lulus = (df["status"] == "LULUS").sum()
    tidak_lulus = (df["status"] == "TIDAK LULUS").sum()

    with open(file_path, "w") as f:
        f.write("=== RINGKASAN NUMPY ===\n")
        f.write(f"Rata-rata: {mean_val}\n")
        f.write(f"Median: {median_val}\n")
        f.write(f"Std Dev: {std_val}\n")
        f.write(f"Min: {min_val}\n")
        f.write(f"Max: {max_val}\n\n")

        f.write("=== RINGKASAN DATAFRAME ===\n")
        f.write(f"Jumlah data: {len(df)}\n")
        f.write(f"LULUS: {lulus}\n")
        f.write(f"TIDAK LULUS: {tidak_lulus}\n")


# ========================
# OOP – GRADEBOOK
# ========================
class GradeBook:
    def __init__(self, df: pd.DataFrame):
        self.df = df

    def average(self) -> float:
        return self.df["nilai"].mean()

    def pass_rate(self, threshold: float = 70.0) -> float:
        lulus = (self.df["nilai"] >= threshold).sum()
        return (lulus / len(self.df)) * 100

    def save_summary(self, path: str):
        lulus = (self.df["status"] == "LULUS").sum()
        tidak_lulus = (self.df["status"] == "TIDAK LULUS").sum()

        with open(path, "a") as f:
            f.write("\n=== GRADEBOOK SUMMARY ===\n")
            f.write(f"Average: {self.average()}\n")
            f.write(f"Pass rate: {self.pass_rate()}%\n")
            f.write(f"LULUS: {lulus}\n")
            f.write(f"TIDAK LULUS: {tidak_lulus}\n")

    def __str__(self):
        return f"GradeBook(jumlah_data={len(self.df)}, rata={self.average():.2f})"


# ========================
# DEMO
# ========================
if __name__ == "__main__":

    print("=== NUMPY ===")
    print("Data:", nilai_array)
    print("Mean:", mean_val)
    print("Median:", median_val)
    print("Std Dev:", std_val)
    print("Min:", min_val)
    print("Max:", max_val)

    print("\n=== PANDAS ===")
    print(df.head())

    # tulis file
    write_summary()

    print("\n=== OOP: GRADEBOOK ===")
    gb = GradeBook(df)

    print(gb)
    print("Average:", gb.average())
    print("Pass rate:", gb.pass_rate(), "%")

    # simpan tambahan ke file
    gb.save_summary(file_path)

    print("\nRingkasan disimpan di:", file_path)