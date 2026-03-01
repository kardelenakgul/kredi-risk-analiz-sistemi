import sqlite3
import os
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

DB_DIR = os.path.join(os.path.dirname(__file__), 'data')
DB_PATH = os.path.join(DB_DIR, 'banking.db')

def init_db() -> None:
    """SQLite veri tabanını ve gerekli tabloları güvenli bir şekilde oluşturur."""
    os.makedirs(DB_DIR, exist_ok=True)
    conn = None # Bağlantıyı başta None olarak tanımlıyoruz
    
    try:
        logging.info("Sistem: Veri tabanına bağlanılıyor...")
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute('''CREATE TABLE IF NOT EXISTS Customers (...)''') # Kolay okuma için buraları kısalttım, önceki tablonun aynısını koruyabilirsin.
        cursor.execute('''CREATE TABLE IF NOT EXISTS Banks (...)''')
        cursor.execute('''CREATE TABLE IF NOT EXISTS LoanApplications (...)''')

        conn.commit()
        logging.info("Sistem: SQLite tabloları başarıyla doğrulandı/oluşturuldu.")

    # Error Handling (Hata Yakalama)
    except sqlite3.Error as e:
        logging.error(f"Veri Tabanı Hatası: Tablolar oluşturulurken bir sorun oluştu! Detay: {e}")
    
    # Finally bloğu: Hata olsa da olmasa da bağlantıyı güvenli bir şekilde kapatır
    finally:
        if conn:
            conn.close()
            logging.info("Sistem: Veri tabanı bağlantısı güvenli bir şekilde kapatıldı.")

def save_loan_application(customer_id: int, bank_id: int, requested_amount: float, term_months: int, is_approved: bool, calculated_interest: float) -> None:
    """Kredi başvuru sonucunu veri tabanındaki LoanApplications tablosuna kaydeder."""
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # SQL INSERT komutu ile verileri tabloya yazıyoruz
        cursor.execute('''
            INSERT INTO LoanApplications 
            (customer_id, bank_id, requested_amount, term_months, is_approved, calculated_interest)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (customer_id, bank_id, requested_amount, term_months, is_approved, calculated_interest))
        
        conn.commit()
        durum = "ONAYLANDI" if is_approved else "REDDEDİLDİ"
        logging.info(f"Veri Tabanı: Kredi başvurusu sisteme kaydedildi (Durum: {durum})")
        
    except sqlite3.Error as e:
        logging.error(f"Veri Tabanı Hatası: Başvuru kaydedilemedi! Detay: {e}")
    finally:
        if conn:
            conn.close()

if __name__ == '__main__':
    init_db()