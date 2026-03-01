from abc import ABC, abstractmethod

# Abstraction (Soyut Sınıf): Diğer bankalar için bir şablon görevi görür
class Bank(ABC):
    def __init__(self, bank_id, name, base_interest_rate):
        self.bank_id = bank_id
        self.name = name
        self.base_interest_rate = base_interest_rate

    # Polymorphism için altyapı: Her alt sınıf bu metodu kendine göre DOLDURMAK ZORUNDA
    @abstractmethod
    def calculate_loan(self, amount, term_months, credit_score):
        pass

# Inheritance (Kalıtım): QNB sınıfı Banka şablonunu miras alıyor
class QNBBank(Bank):
    def calculate_loan(self, amount, term_months, credit_score):
        # Polymorphism: QNB'nin kendi kredi hesaplama mantığı (Örn: Skoru yüksek olana faiz indirimi)
        final_rate = self.base_interest_rate
        if credit_score >= 1500:
            final_rate -= 0.15  
        
        total_payment = amount + (amount * (final_rate / 100) * term_months)
        return final_rate, total_payment

# Inheritance (Kalıtım): Garanti sınıfı Banka şablonunu miras alıyor
class GarantiBank(Bank):
    def calculate_loan(self, amount, term_months, credit_score):
        # Polymorphism: Garanti'nin kendi hesaplama mantığı (Örn: Uzun vadeye ek faiz)
        final_rate = self.base_interest_rate
        if term_months > 24:
            final_rate += 0.20  
        
        total_payment = amount + (amount * (final_rate / 100) * term_months)
        return final_rate, total_payment