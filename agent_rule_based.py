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

AGENT_NAME = "NARA-RB"


def tampilkan_menu():
    print(f"\n=== MENU {AGENT_NAME} ===")
    print("1. Kalkulator")
    print("2. Cek Waktu")
    print("3. Konversi Satuan")
    print("4. Konversi Suhu")
    print("5. Hitung BMI")
    print("6. File Tools")
    print("7. Kembali")


def jalankan_nara_rb():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-7): ").strip()

        if pilihan == "7":
            break

        elif pilihan == "1":
            a = float(input("Angka 1: "))
            op = input("Operator (+-*/): ")
            b = float(input("Angka 2: "))
            print(f"{AGENT_NAME}:", kalkulator(a, b, op))

        elif pilihan == "2":
            print(f"{AGENT_NAME}:", cek_waktu())

        elif pilihan == "3":
            nilai = float(input("Nilai: "))
            dari = input("Dari satuan: ")
            ke = input("Ke satuan: ")
            print(f"{AGENT_NAME}:", konversi_satuan(nilai, dari, ke))

        elif pilihan == "4":
            nilai = float(input("Nilai suhu: "))
            dari = input("Dari (C/F): ").upper()
            ke = input("Ke (C/F): ").upper()
            print(f"{AGENT_NAME}:", konversi_suhu(nilai, dari, ke))

        elif pilihan == "5":
            berat = float(input("Berat (kg): "))
            tinggi = float(input("Tinggi (cm): "))
            print(f"{AGENT_NAME}:", hitung_bmi(berat, tinggi))

        elif pilihan == "6":
            nama_file = input("Nama file: ")
            if not os.path.exists(nama_file):
                print(f"{AGENT_NAME}: File tidak ditemukan")
                continue
            print(ringkas_file(nama_file))

        else:
            print(f"{AGENT_NAME}: Pilihan tidak valid")
