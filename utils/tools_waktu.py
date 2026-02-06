import datetime

def cek_waktu():
    sekarang = datetime.datetime.now()
    
    jam = sekarang.strftime("%H:%M:%S")
    tanggal = sekarang.strftime("%d-%m-%Y")

    return f"Jam : {jam}\nTanggal : {tanggal}"
