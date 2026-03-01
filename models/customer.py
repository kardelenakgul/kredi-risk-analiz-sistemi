import logging

# Loglama ayarı: Konsola tarih, hata seviyesi ve mesajı basacak
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class Customer:
    # Type Hints (-> None, : int, : str) ekledik
    def __init__(self, customer_id: int, first_name: str, last_name: str, tc_identity: str, 
                 monthly_income: float, current_debt: float, credit_score: int) -> None:
        
        # 1. Input Validation (Veri Doğrulama)
        if not (tc_identity.isdigit() and len(tc_identity) == 11):
            logging.error(f"Kritik Hata: Geçersiz TC Kimlik No formatı girildi ({tc_identity})")
            raise ValueError("TC Kimlik Numarası 11 haneli ve sadece rakamlardan oluşmalıdır.")
        
        if monthly_income < 0 or current_debt < 0 or credit_score < 0:
            logging.error("Kritik Hata: Finansal değerler (maaş, borç, skor) negatif girilemez.")
            raise ValueError("Finansal değerler negatif olamaz.")

        self.customer_id = customer_id
        self.first_name = first_name
        self.last_name = last_name
        
        # Encapsulation
        self.__tc_identity = tc_identity
        self.__monthly_income = float(monthly_income)
        self.__current_debt = float(current_debt)
        self.__credit_score = int(credit_score)
        
        # Başarılı işlem logu
        logging.info(f"Sistem: {first_name} {last_name} adlı müşteri profili başarıyla oluşturuldu.")

    def get_tc_identity(self) -> str:
        return self.__tc_identity

    def get_credit_score(self) -> int:
        return self.__credit_score
    
    def get_financial_status(self) -> dict:
        return {
            "income": self.__monthly_income,
            "debt": self.__current_debt
        }