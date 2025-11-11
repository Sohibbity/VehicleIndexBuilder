from ClientFactory import ClientFactory
from Models.MakeModel import MakeModel


class VehicleDataRetriever:
    def __init__(self, client_factory: ClientFactory):
        self.client_factory = client_factory


    def retrieve_registry_of_vehicle_makes(self):
        return self.client_factory.market_check_client.retrieve_vehicle_make_registry()

    def retrieve_vehicle_models(self, vehicle_make: str):
        models = self.client_factory.market_check_client.retrieve_vehicle_model_information(vehicle_make)['terms']
        return MakeModel(make = vehicle_make, models = models)

