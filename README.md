# 🏦 Bankacılık Kredi Karşılaştırma ve Risk Analizi Sistemi

Bu proje, **Nesne Tabanlı Programlama (OOP)** prensiplerini ve **Veri Bilimi** yaklaşımlarını birleştirerek geliştirilmiş, dinamik bir kredi risk analiz ve karşılaştırma sistemidir.

## 🚀 Proje Hakkında
Sistem, müşteri finansal verilerini (gelir, borç, kredi skoru) alarak istatistiksel bir risk olasılığı hesaplar. Risk seviyesi uygun bulunan müşteriler için farklı bankaların (QNB, Garanti vb.) polimorfik kurallarına göre kredi faiz ve geri ödeme planları hesaplanır. Onaylanan veya reddedilen tüm işlemler yerel SQLite veri tabanına kaydedilir.

## 🧠 Kullanılan OOP Prensipleri
* **Encapsulation (Kapsülleme):** Müşterilerin TC kimlik numarası, maaşı ve kredi skoru gibi hassas verileri gizlenmiş ve sadece güvenli `getter/setter` metodlarıyla erişime açılmıştır.
* **Abstraction (Soyutlama):** `Bank` isimli soyut temel sınıf (Abstract Base Class) oluşturularak alt bankalar için bir şablon belirlenmiştir.
* **Inheritance (Kalıtım):** Gerçek bankalar (QNB, Garanti), temel `Bank` sınıfından türetilmiştir.
* **Polymorphism (Çok Biçimlilik):** Aynı `calculate_loan` metodu, her banka sınıfının kendi içindeki ticari kurallarına (yüksek skora indirim, uzun vadeye ek faiz vb.) göre farklı sonuçlar üretir.

## 📊 Veri Bilimi ve Risk Motoru (`RiskEngine`)
Müşterinin finansal durumu salt bir onaya tabi tutulmaz. Özel olarak yazılmış risk algoritması:
1. **DTI (Debt to Income Ratio):** Gelir/Borç oranını analiz eder.
2. **Skor Ağırlıklandırması:** Türkiye standartlarındaki kredi skorunu normalize ederek bir risk katsayısı çıkarır.
3. Bu iki metriği ağırlıklandırarak `0` ile `1` arasında istatistiksel bir **Risk Olasılığı** hesaplar ve işlemi otomatik onaylar ya da reddeder.

## 🛠️ Teknik Altyapı
* **Dil:** Python 3.x
* **Veri Tabanı:** SQLite (Gömülü ve ilişkisel tablo yapısı)
* **Clean Code:** `typing` (Type Hints), `logging` (Sistem İzleme) ve `try-except` (Error Handling) entegrasyonları yapılmıştır.

## 📂 Kurulum ve Çalıştırma
Projeyi kendi bilgisayarınızda çalıştırmak için ekstra bir kütüphane kurmanıza gerek yoktur (Standart Python kütüphaneleri kullanılmıştır).

1. Repoyu bilgisayarınıza klonlayın.
2. `database.py` dosyasını bir kez çalıştırarak `.db` dosyasının ve tabloların oluşmasını sağlayın.
3. Kredi sürecini ve risk motorunu test etmek için `main.py` dosyasını çalıştırın.