import asyncio
import logging

from ClientFactory.ClientFactory import ClientFactory
from Config.Constants import INDEX_NAME
from Config.LoggingConfig import configure_logging
from DataRetriever.VehicleDataRetriever import VehicleDataRetriever
from IndexBuilder.IndexBuilder import IndexBuilder
from IndexBuilder.IndexFileWriter import IndexFileWriter


logger = logging.getLogger(__name__)
async def main():
    client_factory = ClientFactory()

    # Data ingestion
    index_file_writer = IndexFileWriter(VehicleDataRetriever(client_factory))
    catalog = await index_file_writer.retrieve_vehicle_catalog()
    index_file_writer.write_catalog_to_csv(catalog)

    index_builder = IndexBuilder(client_factory)
    # Sample Index File
    index_file = "/Users/soheeb/PycharmProjects/VehicleSearchIndex/Indexes/SampleIndex.csv"

    # create index
    index_builder.create_index(index_name = INDEX_NAME)
    # load docs
    index_builder.load_docs_streaming(file_path = index_file)
    # Intentional delay for index population before validation runs
    await asyncio.sleep(1)
    index_builder.verify_index(index_name = INDEX_NAME)















if __name__ == "__main__":
    configure_logging(level=logging.INFO)
    asyncio.run(main())