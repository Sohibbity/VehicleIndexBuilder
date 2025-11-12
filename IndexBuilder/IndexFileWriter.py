import asyncio
import csv
from dataclasses import asdict
from datetime import datetime

from DataRetriever import VehicleDataRetriever
from IndexBuilder.IndexConstants import MAKE, MODELS
from Models import MakeModel


class IndexFileWriter:
    def __init__(self, vehicle_data_retriever: VehicleDataRetriever):
        self.vehicle_data_retriever = vehicle_data_retriever


    async def retrieve_vehicle_catalog(self):
        vehicle_makes_list = self.vehicle_data_retriever.retrieve_registry_of_vehicle_makes()['terms']
        tasks = []
        # Limiting to 15 to preserve free tier API Quota
        for vehicle_make in vehicle_makes_list[:15]:
            # MarketCheck Free Tier is limited to 5 requests/second
            # This is to prevent allotted throughput
            await asyncio.sleep(.5)
            tasks.append(asyncio.wait_for(asyncio.create_task(
                asyncio.to_thread(self.vehicle_data_retriever.retrieve_vehicle_models, vehicle_make)), 5))

        results = await asyncio.gather(*tasks)
        return results

    # Why not Async
    # Upper bound of indexable rows is limited by manufacturer count.
    # Not sure what the real number is, but at most the number is in the low thousands
    # Bottle neck is calling the mc api for model information which is why retrieve_vehicle_catalog is asnyc
    # fix docu
    def write_catalog_to_csv(self, vehicle_catalog: list[MakeModel]):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = f"/Users/soheeb/PycharmProjects/VehicleSearchIndex/Indexes/index-{timestamp}.csv"
        with open(file_path,'w', newline= '') as csvfile:
            fieldnames = [MAKE, MODELS]
            writer = csv.DictWriter(csvfile, fieldnames = fieldnames)
            writer.writeheader()
            writer.writerows([asdict(make_model_info) for make_model_info in vehicle_catalog])
        return file_path



