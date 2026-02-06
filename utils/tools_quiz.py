import random

def buat_quiz_acak(file_soal="quiz.txt", file_jawaban="jawaban.txt", jumlah_soal=5):
    try:
        with open(file_soal, "r", encoding="utf-8") as f:
            soal = [s.strip() for s in f.readlines()]
        with open(file_jawaban, "r", encoding="utf-8") as f:
            jawaban = [j.strip() for j in f.readlines()]
    except FileNotFoundError:
        return "File soal atau jawaban tidak ditemukan!"

    if len(soal) != len(jawaban):
        return "Jumlah soal dan jawaban tidak sama!"

    # pilih index acak
    index_acak = random.sample(range(len(soal)), min(jumlah_soal, len(soal)))
    hasil_quiz = []
    for i, idx in enumerate(index_acak, 1):
        hasil_quiz.append(f"Soal {i}: {soal[idx]}\nJawaban: {jawaban[idx]}")

    return "\n\n".join(hasil_quiz)
