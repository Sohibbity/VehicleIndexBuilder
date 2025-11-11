from ClientFactory import ClientFactory


class VehicleDataRetriever:
    def __init__(self, client_factory: ClientFactory):
        self.client_factory = client_factory


    def retrieve_registry_of_vehicle_makes(self):
        return self.client_factory.market_check_client.retrieve_vehicle_make_registry()

