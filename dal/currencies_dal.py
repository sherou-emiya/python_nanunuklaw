from util.file_util import read_json_as_dict

class CurrenciesDao:
    def retrieve_currency_rates():
        return read_json_as_dict("currency_rates.json")