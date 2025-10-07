from dal.currencies_dal import CurrenciesDao

class CurrenciesBll:
    def show_currency_rates():
        return CurrenciesDao.retrieve_currency_rates()