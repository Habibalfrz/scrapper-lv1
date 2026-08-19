# 📊 Bank Jago Customer Satisfaction Analysis

![Python Version](https://img.shields.io/badge/python-3.9%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)

Proyek ini adalah sistem ekstraksi dan analisis otomatis untuk mengevaluasi kepuasan pengguna aplikasi **Bank Jago** berdasarkan ulasan di Google Play Store. Sistem ini dirancang untuk tim Data Analyst agar dapat mengidentifikasi friksi (friction) pada *customer journey* secara cepat dan terstruktur.

## ✨ Fitur Utama
1. **Automated Scraping:** Mengekstrak ribuan ulasan terbaru dari Google Play Store secara langsung.
2. **Topic Modeling:** Kategorisasi otomatis keluhan pengguna (Akses Akun, Transaksi, UI/UX, dll).
3. **Sentiment Analysis:** Menggunakan model NLP (`w11wo/indonesian-roberta-base-sentiment-classifier`) untuk menentukan sentimen positif, netral, atau negatif dari teks berbahasa Indonesia.
4. **Interactive Dashboard:** Visualisasi data menggunakan Streamlit untuk memantau tren keluhan dan melakukan *deep-dive* pada masalah tertentu.

## 📂 Arsitektur Proyek
```text
.
├── src/                    # Source code utama
│   ├── scraper.py          # Script ekstraksi data dari Play Store
│   ├── processor.py        # Pipeline pembersihan, kategorisasi, dan analisis NLP
│   └── dashboard/
│       └── app.py          # Dashboard interaktif Streamlit
├── data/                   
│   ├── raw/                # Direktori penyimpanan data ulasan mentah (.csv)
│   └── processed/          # Direktori penyimpanan hasil analisis (.csv)
├── requirements.txt        # Daftar dependensi library
├── .gitignore              # Konfigurasi file yang diabaikan git
└── README.md               # Dokumentasi proyek
```

## 🚀 Cara Menjalankan (Setup & Run)

### 1. Persiapan Environment
Sangat disarankan menggunakan Virtual Environment.
```bash
# Clone repository ini
git clone https://github.com/username/bankjago-sentiment-analysis.git
cd bankjago-sentiment-analysis

# Buat virtual environment
python -m venv venv

# Aktifkan virtual environment
# Windows:
venv\Scripts\activate
# MacOS/Linux:
source venv/bin/activate

# Install dependensi
pip install -r requirements.txt
```

### 2. Eksekusi Pipeline Data
Jalankan script secara berurutan untuk mendapatkan data terbaru.

```bash
# Langkah 1: Scrape ulasan terbaru dari Play Store
python src/scraper.py

# Langkah 2: Proses data (Cleaning, Kategori, Analisis Sentimen)
# Catatan: Proses ini memerlukan koneksi internet untuk mengunduh model NLP pada eksekusi pertama.
python src/processor.py
```

### 3. Menjalankan Dashboard
Setelah data diproses dan file `data_final.csv` tersedia di folder `data/processed/`, jalankan dashboard:
```bash
streamlit run src/dashboard/app.py
```
Aplikasi akan terbuka otomatis di browser pada `http://localhost:8501`.

## 🛠 Teknologi yang Digunakan
* **Data Extraction:** `google-play-scraper`
* **Data Manipulation:** `pandas`
* **Machine Learning / NLP:** `transformers` (Hugging Face)
* **Visualization & Web App:** `streamlit`, `plotly`

## 📝 Catatan Tambahan
* Data CSV di-ignore di git repository agar repository tetap ringan dan tidak membocorkan data pengguna.
* Anda bisa mengatur jumlah ulasan yang di-scrape pada variabel `count` di dalam file `src/scraper.py`.
