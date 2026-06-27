# DNA Sequence GC Content Analyzer

DNA Sequence GC Content Analyzer merupakan aplikasi berbasis web yang dikembangkan menggunakan Python dan Flask untuk menganalisis data sekuens DNA dalam format FASTA maupun FASTQ.

Aplikasi ini mampu:

- Menghitung komposisi nukleotida (A, T, G, C)
- Menghitung panjang sekuens
- Menghitung GC Content (%)
- Menampilkan ringkasan hasil analisis
- Menampilkan Top 3 GC Content
- Membuat visualisasi grafik
- Mengunduh hasil analisis dalam format CSV

---

# Teknologi yang Digunakan

- Python
- Flask
- HTML
- CSS
- Matplotlib

---

# Struktur Project

```text
bioseq_analyzer/
│
├── app.py
├── main.py
├── README.md
├── requirements.txt
│
├── modules/
│   ├── parser.py
│   ├── analysis.py
│   ├── ranking.py
│   ├── visualization.py
│   └── exporter.py
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   ├── banner_top.png
│   ├── banner_bottom.png
│   └── style.css
│
├── screenshots/
│   ├── home_page.png
│   ├── analysis_result.png
│   └── gc_visualization.png
│
├── uploads/
├── outputs/
└── rbcl_dataset.fasta
```

---

# Cara Menjalankan Program

1. Clone repository

```bash
git clone https://github.com/nakhwahzulfatulwardah-tech/DNA-Sequence-GC-Analyzer.git
```

2. Masuk ke folder project

```bash
cd DNA-Sequence-GC-Analyzer
```

3. Install library

```bash
pip install -r requirements.txt
```

4. Jalankan aplikasi

```bash
python app.py
```

5. Buka browser

```
http://127.0.0.1:5000
```

---

# Hasil Program

Aplikasi menghasilkan:

- Ringkasan hasil analisis (Summary)
- Top 3 GC Content
- Tabel seluruh sekuens
- Grafik GC Content
- File hasil analisis dalam format CSV

---

# Tampilan Aplikasi

## Halaman Utama

![Home](screenshots/home_page.png)

---

## Halaman Hasil Analisis

![Result](screenshots/analysis_result.png)

---

## Visualisasi GC Content

![Graph](screenshots/gc_visualization.png)