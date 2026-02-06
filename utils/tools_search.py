# tools_search.py
def cari_kata(nama_file, kata):
    """
    Mencari jumlah kemunculan kata dalam file teks (.txt)
    nama_file: nama file teks (harus di folder project atau path lengkap)
    kata: kata yang dicari
    """
    try:
        with open(nama_file, "r", encoding="utf-8") as file:
            teks = file.read().lower()        # semua teks diubah ke lowercase
            kata = kata.lower()               # kata dicari juga lowercase
            jumlah = teks.count(kata)         # hitung kemunculan
            return f"Kata '{kata}' ditemukan {jumlah} kali"
    except FileNotFoundError:
        return "File tidak ditemukan"
    except Exception as e:
        return f"Terjadi error: {e}"
