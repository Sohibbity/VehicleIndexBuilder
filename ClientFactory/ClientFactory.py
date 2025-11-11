import os
from datetime import datetime
from functools import cached_property

from dotenv import load_dotenv
from opensearchpy import OpenSearch

from Clients.MarketCheckClient import MarketCheckClient

load_dotenv()
class ClientFactory:

    @cached_property
    def market_check_client(self):
        print(f"client init time {datetime.now()}")
        return MarketCheckClient(api_key = os.getenv('MARKET_CHECK_API_KEY'))

    @cached_property
    def open_search_client(self):
        print(f"opensearch client init time {datetime.now()}")
        return OpenSearch(
            hosts=[{'host': 'localhost', 'port': 9200}],
            use_ssl=False
        )


