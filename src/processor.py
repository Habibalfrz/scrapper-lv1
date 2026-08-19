import os
import logging
import pandas as pd
from transformers import pipeline

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def categorize_issue(text: str) -> str:
    """
    Mengategorikan ulasan berdasarkan kata kunci (Rule-based Topic Modeling).
    """
    text_lower = str(text).lower()
    
    # Dictionary mapping untuk mempermudah skalabilitas penambahan kata kunci
    # Dictionary diurutkan berdasarkan prioritas (kategori lebih spesifik di atas)
    categories = {
        "Pemblokiran Akun": ['blokir', 'diblokir', 'keblokir', 'beku', 'dibekukan', 'suspend', 'banned'],
        "Kendala Transaksi": ['transfer', 'top up', 'topup', 'saldo', 'nyangkut', 'kepotong', 'kirim', 'gagal', 'belum masuk', 'tf', 'transaksi'],
        "Fitur Pinjaman & Kantong": ['pinjam', 'pinjaman', 'kredit', 'bunga', 'limit', 'kantong', 'dormant', 'biaya', 'potongan'],
        "Akses Akun & Keamanan": ['otp', 'login', 'mati', 'no hp', 'nomer', 'nomor', 'hangus', 'ilang', 'hilang', 'device', 'kode', 'masuk', 'sandi', 'password', 'pin', 'ktp', 'wajah'],
        "Performa UI/UX": ['lemot', 'loading', 'force close', 'keluar', 'berat', 'update', 'bug', 'error', 'eror', 'lag', 'ngelag', 'blank'],
        "Layanan Pelanggan": ['cs', 'customer service', 'email', 'dibalas', 'telepon', 'robot', 'tanggapan', 'respon', 'lambat', 'call center']
    }
    
    for category, keywords in categories.items():
        if any(keyword in text_lower for keyword in keywords):
            return category
    return "Lainnya"

def process_and_analyze_data() -> None:
    """
    Menjalankan pipeline pembersihan data, kategorisasi, dan analisis sentimen berbasis model bahasa.
    """
    input_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'raw', 'review_mentah.csv')
    output_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'processed', 'data_final.csv')
    
    try:
        logging.info(f"Memuat data mentah dari {input_file}...")
        df = pd.read_csv(input_file)
    except FileNotFoundError:
        logging.error(f"File {input_file} tidak ditemukan. Silakan jalankan modul ekstraksi data terlebih dahulu.")
        return

    # Pembersihan Data (Data Cleaning)
    logging.info("Membersihkan data dan menghapus nilai null...")
    df['Komentar'] = df['Komentar'].astype(str)
    df = df.dropna(subset=['Komentar'])

    # Pemodelan Topik (Topic Modeling)
    logging.info("Menerapkan kategorisasi masalah...")
    df['Kategori Masalah'] = df['Komentar'].apply(categorize_issue)

    # Analisis Sentimen (Sentiment Analysis)
    logging.info("Inisialisasi model NLP (Hugging Face) untuk klasifikasi sentimen...")
    sentiment_analyzer = pipeline("sentiment-analysis", model="w11wo/indonesian-roberta-base-sentiment-classifier")

    def get_sentiment(text: str) -> str:
        try:
            # Pembatasan panjang karakter untuk mencegah kegagalan pemrosesan pada model AI
            result = sentiment_analyzer(text[:500])
            return result[0]['label']
        except Exception as e:
            logging.warning(f"Gagal memproses baris teks: {e}")
            return "error"

    logging.info("Mengeksekusi analisis sentimen pada seluruh data (Proses ini mungkin memerlukan waktu)...")
    df['Sentimen'] = df['Komentar'].apply(get_sentiment)

    df.to_csv(output_file, index=False)
    logging.info(f"Pemrosesan data selesai. Hasil akhir disimpan pada {output_file}.")

if __name__ == "__main__":
    process_and_analyze_data()