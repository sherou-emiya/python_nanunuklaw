from util.file_util import read_json_as_dict
from util.input_builder import InputBuilder

class CurrencyService:
    def __init__(self):
        self._currencies = None
    
    def get_currencies(self):
        if not self._currencies:
            self._currencies = read_json_as_dict("currency_rates.json").get("currencies", [])
        return self._currencies
    
    def get_currency_input(self, prompt):
        options = [rates.get("code") for rates in self.get_currencies()]
        return (
            InputBuilder()
            .set_prompt(prompt)
            .set_options(options)
            .set_case("upper")
            .build()
        )
    
    def get_currency_by_code(self, code):
        return next((c for c in self.get_currencies() if c["code"] == code), None)