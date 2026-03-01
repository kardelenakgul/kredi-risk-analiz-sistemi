from database import save_loan_application  # Veritabanı kayıt fonksiyonunu içeri aktardık
from models.customer import Customer
from models.bank import QNBBank, GarantiBank
from models.risk_engine import RiskEngine
import logging

# Sadece main.py içindeki genel bilgi mesajları için basit bir log ayarı
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def main() -> None:
    print("--- Hata Yakalama (Error Handling) ve Loglama Testi ---\n")

    # TEST 1: Geçersiz TC Kimlik Numarası (11 haneden kısa)
    print(">>> TEST 1: Eksik TC Kimlik Numarası deneniyor...")
    try:
        # Bilinçli olarak TC'yi 5 haneli giriyoruz
        hatali_tc_musteri = Customer(2, "Ozan", "Y.", "12345", 40000, 5000, 1500)
    except ValueError as e:
        print(f"Program Çökmesi Engellendi! Yakalanan Hata: {e}\n")


    # TEST 2: Negatif Finansal Değer (Eksi Maaş)
    print(">>> TEST 2: Negatif maaş girişi deneniyor...")
    try:
        # Bilinçli olarak maaşı -5000 giriyoruz
        negatif_maas_musteri = Customer(3, "Kardelen", "K.", "10987654321", -5000, 2000, 1600)
    except ValueError as e:
        print(f"Program Çökmesi Engellendi! Yakalanan Hata: {e}\n")


   # TEST 3: Başarılı Müşteri ve Kredi Süreci
    print(">>> TEST 3: Doğru verilerle süreç başlatılıyor...")
    try:
        gecerli_musteri = Customer(1, "Kardelen", "K.", "12345678901", 35000, 5000, 1600)
        
        # Risk Analizi
        risk_seviyesi, risk_orani = RiskEngine.calculate_risk_probability(gecerli_musteri)
        print(f"Risk Durumu: {risk_seviyesi} (Olasılık: {risk_orani:.2f})")
        
        istenen_kredi = 100000
        vade = 12
        
        # Eğer risk düşükse kredi hesapla ve VERİ TABANINA KAYDET
        if "Onaylanabilir" in risk_seviyesi:
            qnb = QNBBank(1, "QNB", 3.15)
            qnb_faiz, qnb_toplam = qnb.calculate_loan(istenen_kredi, vade, gecerli_musteri.get_credit_score())
            print(f"\n{qnb.name} Bankası Uygulanan Faiz: %{qnb_faiz:.2f} | Toplam: {qnb_toplam:.2f} TL")
            
            # YENİ: Başvuruyu Veri Tabanına Kaydediyoruz
            # Parametreler: (Müşteri ID, Banka ID, Tutar, Vade, Onay Durumu, Hesaplanan Faiz)
            save_loan_application(gecerli_musteri.customer_id, qnb.bank_id, istenen_kredi, vade, True, qnb_faiz)
            
        else:
            print("Sistem Uyarısı: Risk yüksek olduğu için kredi teklifi sunulamadı.")
            # Reddedilen başvuruyu da veri tabanına kaydedebiliriz (Banka ID 0 diyerek genel bir ret atayabiliriz)
            save_loan_application(gecerli_musteri.customer_id, 0, istenen_kredi, vade, False, 0.0)
            
    except ValueError as e:
        print(f"Beklenmeyen Hata: {e}")

if __name__ == "__main__":
    main()