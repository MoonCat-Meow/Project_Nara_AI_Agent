import os
import random

AGENT_NAME = "NARA-MS"

def plan(user_input):
    teks = user_input.lower()
    if teks.startswith("buat quiz dari file"):
        return [("baca_file", teks.split()[-1]), ("buat_quiz", None)]
    if teks == "buat quiz acak":
        return [("quiz_acak", None)]
    return [("fallback", None)]

def act(step, context):
    nama, arg = step

    if nama == "baca_file":
        if not os.path.exists(arg):
            return "ERROR: file tidak ditemukan"
        with open(arg, "r", encoding="utf-8") as f:
            return f.read()

    if nama == "buat_quiz":
        teks = context["last_output"]
        kalimat = [k.strip() for k in teks.split(".") if k.strip()]
        hasil = []
        for i, k in enumerate(kalimat[:3]):
            hasil.append(f"Soal {i+1}: {k}?")
            hasil.append(f"Jawaban {i+1}: {k}")
        return "\n".join(hasil)

    if nama == "quiz_acak":
        with open("quiz.txt") as f:
            soal = [s.strip() for s in f if s.strip()]
        with open("jawaban.txt") as f:
            jawab = [j.strip() for j in f if j.strip()]
        idx = random.sample(range(len(soal)), 5)
        out = []
        for i, n in enumerate(idx):
            out.append(f"Soal {i+1}: {soal[n]}")
            out.append(f"Jawaban {i+1}: {jawab[n]}")
        return "\n".join(out)

    return "ERROR"

def observe(result, context):
    context["last_output"] = result

def reflect(context):
    context["need_retry"] = str(context["last_output"]).startswith("ERROR")

def run_agent(user_input):
    langkah = plan(user_input)
    context = {}

    for step in langkah:
        retry = 0
        while retry < 2:
            hasil = act(step, context)
            observe(hasil, context)
            reflect(context)
            if not context["need_retry"]:
                break
            retry += 1

    return context["last_output"]

def jalankan_nara_ms():
    print(f"\n=== MODE {AGENT_NAME} ===")
    print("ketik 'exit' untuk kembali")

    while True:
        perintah = input("Perintah: ").strip()
        if perintah.lower() == "exit":
            break

        hasil = run_agent(perintah)
        print(f"{AGENT_NAME}:", hasil)
