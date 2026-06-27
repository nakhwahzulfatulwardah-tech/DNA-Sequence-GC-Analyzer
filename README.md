DNA Sequence GC Content Analyzer

DNA Sequence GC Content Analyzer merupakan aplikasi berbasis web yang dikembangkan menggunakan Python dan Flask untuk menganalisis data sekuens DNA dalam format FASTA maupun FASTQ. Aplikasi ini mampu menghitung komposisi nukleotida, panjang sekuens, GC Content, menampilkan statistik hasil analisis, membuat visualisasi grafik, serta mengekspor hasil analisis ke dalam format CSV.

Fitur
Upload file DNA berformat FASTA (.fasta, .fa) dan FASTQ (.fastq, .fq)
Validasi format file
Parsing file FASTA dan FASTQ
Perhitungan jumlah nukleotida A, T, G, dan C
Perhitungan panjang setiap sekuens
Perhitungan GC Content (%)
Menampilkan ringkasan hasil analisis
Menampilkan Top 3 sekuens dengan GC Content tertinggi
Visualisasi GC Content menggunakan grafik batang
Mengunduh hasil analisis dalam format CSV
Antarmuka berbasis web menggunakan Flask

Teknologi yang Digunakan
Python
Flask
HTML
CSS
Matplotlib

Struktur Project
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

Cara Menjalankan Program
Clone repository.
git clone https://github.com/username/bioseq_analyzer.git
Masuk ke folder project.
cd bioseq_analyzer
Install library yang dibutuhkan.
pip install -r requirements.txt
Jalankan aplikasi.
python app.py
Buka browser dan akses alamat berikut.
http://127.0.0.1:5000

Hasil Program
Ringkasan hasil analisis (Summary)
Top 3 GC Content tertinggi
Tabel seluruh sekuens
Grafik GC Content
File hasil analisis dalam format CSV


# 📸 Tampilan Aplikasi

## Halaman Utama

![Home](screenshots/home_page.png)



## Halaman Hasil Analisis

![Result](screenshots/analysis_result.png)



## Visualisasi GC Content

![Graph](screenshots/gc_visualization.png)