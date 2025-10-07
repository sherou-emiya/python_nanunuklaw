from controller.foreign_exchange import ForeignExchange
from bll.convert_money_bll import ConvertMoneyBll

class MenuFactory:
    
    def create_instance(self, source):
        object_map = {
            "view": ForeignExchange.display_currency_rates,
            "convert": ConvertMoneyBll().get_value
        }

        if source not in object_map:
            raise ValueError(f"Invalid source provided: {source}")

        return object_map[source]()
