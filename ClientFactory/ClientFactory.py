import os
from datetime import datetime
from functools import cached_property

from dotenv import load_dotenv

from Clients.MarketCheckClient import MarketCheckClient

load_dotenv()
class ClientFactory:

    @cached_property
    def market_check_client(self):
        print(f"client init time {datetime.now()}")
        return MarketCheckClient(api_key = os.getenv('MARKET_CHECK_API_KEY'))

