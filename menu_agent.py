from agent_multistep import run_agent
from utils import (
    kalkulator,
    cek_waktu,
    konversi_satuan,
    konversi_suhu,
    hitung_bmi,
    cari_kata,
    ringkas_file
)
import os


# =========================
# PILIH AGENT
# =========================

def pilih_agent():
    print("\n=== PILIH AGENT ===")
    print("1. NARA-RB (Rule Based)")
    print("2. NARA-MS (Multi Step)")
    print("3. Keluar")
    return input("Pilih agent (1-3): ").strip()


# =========================
# MENU (DIPAKAI KEDUANYA)
# =========================

def tampilkan_menu(agent_name):
    print(f"\n=== MENU {agent_name} ===")
    print("1. Kalkulator")
    print("2. Cek Waktu")
    print("3. Konversi Satuan")
    print("4. Konversi Suhu (C ↔ F)")
    print("5. Hitung BMI")
    print("6. File Tools")
    print("7. Kembali")


# =========================
# NARA - RULE BASED
# =========================

AGENT_RB = "NARA-RB"

def jalankan_agent_rb():
    while True:
        tampilkan_menu(AGENT_RB)
        pilihan = input("Pilih menu (1-7): ").strip()

        if pilihan == "7":
            break

        elif pilihan == "1":
            a = float(input("Angka pertama: "))
            op = input("Operator (+ - * /): ")
            b = float(input("Angka kedua: "))
            print(f"{AGENT_RB}:", kalkulator(a, b, op))

        elif pilihan == "2":
            print(f"{AGENT_RB}:", cek_waktu())

        elif pilihan == "3":
            nilai = float(input("Nilai: "))
            dari = input("Dari satuan: ")
            ke = input("Ke satuan: ")
            print(f"{AGENT_RB}:", konversi_satuan(nilai, dari, ke))

        elif pilihan == "4":
            nilai = float(input("Nilai suhu: "))
            dari = input("Dari (C/F): ").upper()
            ke = input("Ke (C/F): ").upper()
            print(f"{AGENT_RB}:", konversi_suhu(nilai, dari, ke))

        elif pilihan == "5":
            berat = float(input("Berat (kg): "))
            tinggi = float(input("Tinggi (cm): "))
            print(f"{AGENT_RB}:", hitung_bmi(berat, tinggi))

        elif pilihan == "6":
            print("\n--- FILE TOOLS ---")
            print("1 = Cari kata")
            print("2 = Ringkas file")

            aksi = input("Pilih aksi (1-2): ").strip()
            nama_file = input("Nama file: ").strip()

            if not os.path.exists(nama_file):
                print(f"{AGENT_RB}: File tidak ditemukan")
                continue

            if aksi == "1":
                kata = input("Kata yang dicari: ")
                hasil = cari_kata(nama_file, kata)
            elif aksi == "2":
                hasil = ringkas_file(nama_file)
            else:
                print("Aksi tidak valid")
                continue

            print(f"{AGENT_RB}:\n{hasil}")


# =========================
# NARA - MULTI STEP
# =========================

AGENT_MS = "NARA-MS"

def jalankan_agent_ms():
    while True:
        tampilkan_menu(AGENT_MS)
        pilihan = input("Pilih menu (1-7): ").strip()

        if pilihan == "7":
            break

        elif pilihan == "1":
            expr = input("Masukkan ekspresi (contoh 10+5*2): ")
            hasil = run_agent(f"hitung {expr}")

        elif pilihan == "2":
            hasil = run_agent("cek waktu sekarang")

        elif pilihan == "3":
            nilai = input("Nilai: ")
            dari = input("Dari satuan: ")
            ke = input("Ke satuan: ")
            hasil = run_agent(f"konversi satuan {nilai} dari {dari} ke {ke}")

        elif pilihan == "4":
            nilai = input("Nilai suhu: ")
            dari = input("Dari (C/F): ")
            ke = input("Ke (C/F): ")
            hasil = run_agent(f"konversi suhu {nilai} dari {dari} ke {ke}")

        elif pilihan == "5":
            berat = input("Berat (kg): ")
            tinggi = input("Tinggi (cm): ")
            hasil = run_agent(f"hitung bmi {berat} {tinggi}")

        elif pilihan == "6":
            print("\n--- FILE TOOLS ---")
            print("1 = Cari kata")
            print("2 = Ringkas file")
            print("3 = Buat quiz")

            aksi = input("Pilih aksi (1-3): ").strip()

            if aksi == "1":
                file = input("Nama file: ")
                kata = input("Kata: ")
                hasil = run_agent(f"cari kata {kata} di file {file}")

            elif aksi == "2":
                file = input("Nama file: ")
                hasil = run_agent(f"buat ringkasan file {file}")

            elif aksi == "3":
                hasil = run_agent("buat quiz acak")

            else:
                print("Aksi tidak valid")
                continue

        else:
            print("Pilihan menu tidak valid")
            continue

        print(f"\n{AGENT_MS}:\n{hasil}")


# =========================
# LOOP UTAMA
# =========================

def jalankan_agent():
    while True:
        pilihan = pilih_agent()

        if pilihan == "1":
            jalankan_agent_rb()
        elif pilihan == "2":
            jalankan_agent_ms()
        elif pilihan == "3":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid!")
