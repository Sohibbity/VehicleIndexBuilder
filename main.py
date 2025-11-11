import time
from datetime import datetime

from ClientFactory.ClientFactory import ClientFactory
from DataRetriever.VehicleDataRetriever import VehicleDataRetriever


def main():
    print("hello_world")


if __name__ == "__main__":
    client_factory = ClientFactory()

    vehicle_data_retriever = VehicleDataRetriever(client_factory)
    print(f" vehicle data retriever init: {datetime.now()}")
    time.sleep(55)
    vehicle_makes_list = vehicle_data_retriever.retrieve_registry_of_vehicle_makes()['terms']
    print(f"test result here: {vehicle_makes_list}")