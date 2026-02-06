def konversi_satuan(nilai, dari, ke):
    if dari == "cm" and ke == "m":
        return nilai / 100
    elif dari == "m" and ke == "cm":
        return nilai * 100
    elif dari == "kg" and ke == "gram":
        return nilai * 1000
    elif dari == "gram" and ke == "kg":
        return nilai / 1000
    else:
        return "Konversi tidak didukung"
