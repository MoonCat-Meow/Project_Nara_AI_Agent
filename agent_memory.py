import json

AGENT_NAME = "NARA-MEM"
memory_chat = []

def simpan_chat(role, content):
    memory_chat.append({"role": role, "content": content})

def tampilkan_ringkas_chat(n=5):
    return memory_chat[-n:]

def save_memory(path="memory_chat.json"):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(memory_chat, f, indent=2)

def load_memory(path="memory_chat.json"):
    global memory_chat
    try:
        with open(path, "r", encoding="utf-8") as f:
            memory_chat = json.load(f)
    except FileNotFoundError:
        memory_chat = []

def agent_jawab(user_input: str):
    teks = user_input.lower().strip()

    if teks == "ringkas chat":
        return tampilkan_ringkas_chat()

    return "Perintah tidak dikenali"\

def jalankan_nara_mem():
    print(f"\n=== MODE {AGENT_NAME} ===")
    print("ketik 'exit' untuk kembali")

    load_memory()

    while True:
        q = input("Kamu: ").strip()
        if q.lower() == "exit":
            save_memory()
            break

        simpan_chat("user", q)
        jawaban = agent_jawab(q)
        simpan_chat("agent", jawaban)
        print(f"{AGENT_NAME}:", jawaban)
