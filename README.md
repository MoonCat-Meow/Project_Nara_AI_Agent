# 🤖 Tugas Praktikum Python & AI Agent

## 👤 Identitas Mahasiswa
- **Nama** : FARIS SYAFIQ  
- **NIM** : 230103248  
- **Kelas** : TI23C1  
- **Program Studi** : Teknik Informatika  
- **Mata Kuliah** : Pemrograman Python  
- **Dosen Pengampu** : TRYONO, M.Kom.

---

## 📋 Deskripsi Tugas
Tugas ini merupakan implementasi **Praktikum 7 dan Praktikum 8** pada mata kuliah Pemrograman Python, yang berfokus pada pembuatan **AI Agent berbasis Rule-Based dan Multi-Step Planning** dengan sistem memory menggunakan file JSON.

---

## 🎯 Praktikum 7: Agent Rule-Based
Fokus pada pembuatan agent sederhana berbasis **rule-based (pattern matching)** dengan beberapa tools terintegrasi.

### ✅ Fitur Utama
- 6 Tools utama:
  - Kalkulator
  - Kamus Digital
  - Baca File
  - Konversi Suhu
  - Hitung BMI
  - Cari Kata dalam File
- 🎁 Bonus Feature:
  - Ringkas File
- Pattern Matching menggunakan keyword detection
- Error handling dengan fallback response

---

## 🎯 Praktikum 8: Memory & Multi-Step Agent
Pengembangan agent menjadi lebih kompleks dengan **memory system** dan **multi-step reasoning**.

### ✅ Fitur Utama
- Short-Term Memory (riwayat percakapan sementara)
- Long-Term Memory (penyimpanan data ke file JSON)
- Multi-Step Planning:
  - **Plan → Act → Observe → Reflect**
- Task Manager berbasis JSON
- Tracking status tugas (pending / completed)

---

## 📸 Hasil Screenshot (Wajib Dilampirkan)
### 1️⃣ Agent Rule-Based (Praktikum 7)
![Agent Rule-Based](screenshot/1.%20Agent%20Rule-Based%20(Praktikum%207).png)
Demonstrasi 6 tools utama:
- Kalkulator  
- Kamus  
- Baca File  
- Konversi Suhu  
- Hitung BMI  
- Cari Kata  
- Bonus: Ringkas File  

📌 Screenshot menu agent dan hasil eksekusi tiap tool.

---

### 2️⃣ Agent Memory Basic (Praktikum 8)
![Agent Multistep](screenshot/2.%20Agent%20Memory%20Basic%20(Praktikum%208).png)
Isi screenshot:

Folder utils/

File:

agent_rule_based.py

agent_multistep.py

agent_memory.py

menu_agent.py

main.py

memory.json

quiz.txt, materi.txt

🎯 Ini berfungsi sebagai bukti:

Modular design

Separation of concerns

Integrasi agent RB & MS
Demonstrasi:
- Short-term memory (percakapan berjalan)
- Long-term memory (data tersimpan di JSON)

📌 Screenshot interaksi agent dan isi file memory JSON.

---

### 3️⃣ Struktur folder Agent
![Agent Rule-Based](screenshot/3.%20Struktuer%20folder.png)
Isi screenshot:

Folder utils/
File:
agent_rule_based.py
agent_multistep.py
agent_memory.py
menu_agent.py
main.py
memory.json
quiz.txt, materi.txt

🎯 Ini berfungsi sebagai bukti:
Modular design
Separation of concerns
Integrasi agent RB & MS

---

### 4️⃣ Menu Agent RB & MS
![Agent Rule-Based](screenshot/4.%20Menu%20Agent%20RB%20&%20MS.png)
Demonstrasi:
🎯 Ini membuktikan:
2 agent berbeda
Nama agent berbeda
Menu sama, logika berbeda
Sesuai praktikum D1–D5

---

## ✅ Fitur yang Diimplementasikan

### 🔧 Tools (Praktikum 7)
- **Kalkulator**: Operasi matematika dasar dan kompleks
- **Kamus Digital**: Pencarian definisi kata
- **Baca File**: Membaca file teks dengan error handling
- **Konversi Suhu**: Celsius ↔ Fahrenheit
- **Hitung BMI**: Auto-detect satuan (cm/m) + kategori kesehatan
- **Cari Kata**: Pencarian kata dalam file beserta jumlah kemunculan
- **Ringkas File**: (Bonus) Ringkasan isi file teks

---

### 🧠 Memory System (Praktikum 8)
- Short-Term Memory: Menyimpan riwayat percakapan sementara
- Long-Term Memory: Penyimpanan data ke file JSON
- Chat History Tracking
- Auto load & save memory saat program dijalankan

---

### 🔄 Multi-Step Agent
- Planning: Memecah task kompleks menjadi beberapa langkah
- Acting: Eksekusi tool sesuai rencana
- Observing: Memantau hasil setiap langkah
- Reflecting: Evaluasi hasil dan pengambilan keputusan lanjutan

---

### 📋 Task Manager
- Add Task: Menambahkan task baru dengan ID otomatis
- View Tasks: Menampilkan daftar task beserta status
- Complete Task: Mengubah status task menjadi selesai
- JSON Persistence: Penyimpanan data task ke file JSON

---

## 🎯 Konsep yang Dipahami
- Rule-Based Agent dengan keyword detection
- Short-Term dan Long-Term Memory
- JSON Persistence untuk aplikasi stateful
- Multi-Step Planning dan reasoning loop
- Error handling dan fallback mechanism
- Modular tool integration
- State management dalam AI Agent

---

## 📝 Kesimpulan
Praktikum 7 dan 8 berhasil diimplementasikan sesuai dengan seluruh requirement yang diberikan. Sistem AI Agent mampu:

- 🔧 Menggunakan berbagai tools dengan pendekatan rule-based
- 🧠 Menyimpan dan memuat memory untuk kontinuitas percakapan
- 🔄 Menyelesaikan task kompleks menggunakan multi-step planning
- 📋 Mengelola task dengan penyimpanan data berbasis JSON

Seluruh fitur terintegrasi dalam sistem menu agent dan dijalankan melalui `main.py` sebagai antarmuka utama.
