# tools_ringkas.py
import re

def ringkas_file(nama_file, jumlah_kalimat=2):
    try:
        with open(nama_file, "r", encoding="utf-8") as file:
            teks = file.read().strip()
            kalimat = re.split(r'(?<=[.!?]) +', teks)
            ringkasan = ' '.join(kalimat[:jumlah_kalimat])
            return ringkasan
    except FileNotFoundError:
        return "File tidak ditemukan"
