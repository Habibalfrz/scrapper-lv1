import os
import logging
import pandas as pd
from google_play_scraper import Sort, reviews

# Konfigurasi logging standar
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def fetch_playstore_reviews(app_id: str = 'com.jago.digitalBanking', count: int = 10000) -> None:
    """
    Mengekstrak data ulasan terbaru dari Google Play Store dan menyimpannya dalam format CSV.
    
    Args:
        app_id (str): Application ID pada Google Play Store.
        count (int): Jumlah ulasan yang akan diekstrak.
    """
    logging.info(f"Memulai ekstraksi data untuk app_id: {app_id} (Target: {count} ulasan).")
    
    try:
        result, _ = reviews(
            app_id,
            lang='id',
            country='id',
            sort=Sort.NEWEST,
            count=count
        )
        
        df = pd.DataFrame(result)
        df = df[['userName', 'content', 'score', 'at']]
        df.columns = ['Username', 'Komentar', 'Rating', 'Tanggal']
        
        # Penyeragaman format tanggal
        df['Tanggal'] = pd.to_datetime(df['Tanggal']).dt.strftime('%Y-%m-%d')
        
        output_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'raw', 'review_mentah.csv')
        df.to_csv(output_file, index=False)
        logging.info(f"Ekstraksi data selesai. Disimpan pada {output_file}.")
        
    except Exception as e:
        logging.error(f"Terjadi kesalahan saat mengekstrak data: {e}")

if __name__ == "__main__":
    fetch_playstore_reviews()