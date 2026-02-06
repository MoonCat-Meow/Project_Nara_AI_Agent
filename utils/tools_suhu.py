# tools_suhu.py
def konversi_suhu(nilai, dari, ke):
    if dari == "C" and ke == "F":
        return (nilai * 9/5) + 32
    elif dari == "F" and ke == "C":
        return (nilai - 32) * 5/9
    else:
        return "Konversi tidak valid (gunakan C atau F)"
