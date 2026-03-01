from typing import Tuple
from models.customer import Customer  # Customer sınıfını Type Hint için içeri aktardık

class RiskEngine:
    @staticmethod
    def calculate_risk_probability(customer: Customer) -> Tuple[str, float]:
        """
        Müşterinin finansal verilerini alarak istatistiksel bir risk olasılığı hesaplar.
        """
        financials = customer.get_financial_status()
        income = financials["income"]
        debt = financials["debt"]
        credit_score = customer.get_credit_score()

        dti_ratio = debt / income if income > 0 else 1.0
        score_risk = max(0, (1900 - credit_score) / 1900)
        
        total_risk_probability = (score_risk * 0.6) + (dti_ratio * 0.4)
        
        if total_risk_probability < 0.25:
            risk_level = "Düşük Risk (Onaylanabilir)"
        elif total_risk_probability < 0.50:
            risk_level = "Orta Risk (Manuel İnceleme)"
        else:
            risk_level = "Yüksek Risk (Reddedilmeli)"
            
        return risk_level, total_risk_probability