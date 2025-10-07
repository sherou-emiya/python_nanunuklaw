from bll.currencies_bll import CurrenciesBll

class ForeignExchange:
    def display_currency_rates():
        data = CurrenciesBll.show_currency_rates()
        print("Source Ccy   \t\t    Target Ccy   \t\t   Rate")
        for currency in data.get("currencies", []):
            for target, rate in currency.get("conversions", {}).items():
                print(f"{currency.get('code', 'Unknown')} \t\t\t    {target} \t\t\t   {rate}")
