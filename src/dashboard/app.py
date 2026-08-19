import os
import streamlit as st
import pandas as pd
import plotly.express as px

# Konfigurasi Halaman
st.set_page_config(page_title="Dashboard Evaluasi Kepuasan Pengguna", layout="wide")

def main():
    # Bagian Header
    st.title("Dashboard Analisis Sentimen: Evaluasi Kepuasan Pengguna")
    st.markdown("**Role:** Data Analyst | **Fokus Utama:** Mengidentifikasi Friksi (Friction) pada Customer Journey")
    st.markdown("---")

    @st.cache_data
    def load_data(file_path: str) -> pd.DataFrame:
        return pd.read_csv(file_path)

    try:
        df = load_data(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'data', 'processed', 'data_final.csv'))

        # Indikator Kinerja Utama (Key Metrics)
        total_reviews = len(df)
        total_negative = len(df[df['Sentimen'] == 'negative'])
        access_issues = len(df[df['Kategori Masalah'] == 'Akses Akun & Keamanan'])
        
        col_metric1, col_metric2, col_metric3 = st.columns(3)
        col_metric1.metric("Total Ulasan Dianalisis", total_reviews)
        col_metric2.metric("Total Sentimen Negatif", total_negative)
        col_metric3.metric("Total Keluhan Akses/Login", access_issues)
        
        st.markdown("---")

        # Visualisasi Data
        col_chart1, col_chart2 = st.columns(2)

        with col_chart1:
            st.subheader("Distribusi Kategori Keluhan")
            category_count = df['Kategori Masalah'].value_counts().reset_index()
            category_count.columns = ['Kategori', 'Jumlah']
            
            fig_bar = px.bar(
                category_count, 
                x='Kategori', 
                y='Jumlah', 
                color='Kategori', 
                text_auto=True
            )
            st.plotly_chart(fig_bar, use_container_width=True)

        with col_chart2:
            st.subheader("Tren Keluhan Berdasarkan Tanggal")
            trend_daily = df.groupby('Tanggal').size().reset_index(name='Jumlah Keluhan')
            
            fig_line = px.line(
                trend_daily, 
                x='Tanggal', 
                y='Jumlah Keluhan', 
                markers=True
            )
            st.plotly_chart(fig_line, use_container_width=True)

        st.markdown("---")
        
        # Tabel Analisis Lanjutan (Deep Dive)
        st.subheader("Analisis Lanjutan: Akses Akun & Keamanan (Sentimen Negatif)")
        st.write("Daftar ulasan pengguna yang mengalami kendala terkait verifikasi, OTP, nomor hangus, dan akses masuk.")
        
        df_access = df[(df['Kategori Masalah'] == 'Akses Akun & Keamanan') & (df['Sentimen'] == 'negative')]
        st.dataframe(df_access[['Tanggal', 'Username', 'Rating', 'Komentar']], use_container_width=True)

    except FileNotFoundError:
        st.error("Data final tidak ditemukan. Pastikan proses ekstraksi dan pemrosesan data (scraper.py dan processor.py) telah dieksekusi dengan hasil akhir os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'data', 'processed', 'data_final.csv').")

if __name__ == "__main__":
    main()