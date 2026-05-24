# ⚽ AI Player Scouting

## 📌 Deskripsi

Proyek ini merupakan sistem pendukung keputusan berbasis AI untuk mode Ultimate Team pada EA FC 26. Sistem dirancang untuk menganalisis performa permainan pengguna, mengidentifikasi gaya bermain dan kelemahan, memberikan rekomendasi pemain yang sesuai, serta menghasilkan insight yang mudah dipahami.

Sistem menggabungkan beberapa pendekatan AI untuk menyediakan:

- Analisis performa pemain
- Rekomendasi pemain yang dipersonalisasi
- Explainable AI dan progression guidance

---

## ⚙️ Teknologi yang Digunakan

- Python 3
- Pandas
- NumPy
- Scikit-learn
- OpenAI / OpenRouter API

---

## 🧠 AI yang Digunakan

### Analytical AI (Self-trained ML)
Digunakan untuk:

- Mengidentifikasi playstyle pengguna
- Mendeteksi kelemahan performa

Metode:

- K-Means Clustering
- Rule-based Weakness Detection

---

### Recommendation AI (Custom AI)

Digunakan untuk:

- Menentukan kebutuhan pemain berdasarkan hasil analisis
- Merekomendasikan pemain yang paling sesuai

Metode:

- Need Profile Generation
- Cosine Similarity

---

### Generative AI (AI-as-a-Service)

Digunakan untuk:

- Menjelaskan hasil analisis
- Menjelaskan alasan rekomendasi
- Memberikan progression guidance

Metode:

- Large Language Model (LLM API)

---

## 🧩 Struktur Project

```text
tugas-besar-II4012-Kel8-K1
│
├── data
│   ├── ea_fc_26_master_fix.csv
│   ├── EDA.ipynb
│   └── user_performance.csv
│
├── model
│   ├── __init__.py
│   ├── analytical.py
│   ├── recommendations.py
│   └── generative.py
│
├── main.py
├── README.md
├── requirements.txt
├── .env.example
└── .gitignore
```

---

## 🔄 Alur Sistem

1. User performance data dimasukkan ke sistem
2. Analytical AI menganalisis performa permainan
3. Sistem mengidentifikasi playstyle dan weakness
4. Recommendation AI membangun kebutuhan pemain
5. Sistem mencari pemain yang paling sesuai
6. Generative AI menghasilkan insight dan rekomendasi
7. Hasil akhir ditampilkan kepada pengguna

---

## 🚀 Cara Menjalankan

Install dependency:

```bash
pip install -r requirements.txt
```

Buat file `.env`

```text
OPENROUTER_API_KEY=your_api_key
```

Jalankan program:

```bash
python main.py
```

Input:

```text
Enter User Name:
User1
```

---


## ⚠️ Catatan

- File `.env` tidak di-commit karena berisi API key
- Dataset user performance menggunakan data simulasi
- Sistem saat ini belum mempertimbangkan chemistry dan komposisi squad secara penuh
- terdapat dua user sebagai simulasi sistem

---

## 👥 Penulis

Kelompok 8 - K1 
Ananda Farhan Raihandra - 18222084
II4012 Artificial Intelligence Project