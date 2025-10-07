from util.input_builder import InputBuilder
from .currency_service import CurrencyService

class ConvertMoneyBll(CurrencyService):
    def get_value(self):
        source_ccy = self.get_currency_input("Source ccy: ")
        target_ccy = self.get_currency_input("Target ccy: ")
        amount = InputBuilder().set_prompt(f"Amount in {source_ccy}: ").set_type(float).build()
        
        converted_amount = self.converted_amount(source_ccy, target_ccy, amount)
        print(f"Converted amount: {converted_amount}" if converted_amount 
              else "Conversion failed. Please check the input currencies.")

    def converted_amount(self, source, target, amount):
        source_currency = self.get_currency_by_code(source)
        target_currency = self.get_currency_by_code(target)
        
        if not (source_currency and target_currency):
            return None
            
        rate = source_currency["conversions"].get(target)
        return f"{target_currency.get('symbol', '')}{round(amount * rate, 2)}" if rate else None