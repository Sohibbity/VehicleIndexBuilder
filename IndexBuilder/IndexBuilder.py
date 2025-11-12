import ast
import csv
import logging

from opensearchpy import helpers

from ClientFactory import ClientFactory
from Config.Constants import INDEX_NAME
from IndexBuilder.IndexConstants import VEHICLE_INDEX_SCHEMA, MAKE, MODELS

from Models.MakeModel import MakeModel

logger = logging.getLogger(__name__)
class IndexBuilder:
    def __init__(self, client_factory: ClientFactory):
        self.client_factory = client_factory
        self.vehicle_catalog_items: list[MakeModel] = []

    def create_index(self, index_name: str = INDEX_NAME):
        if self.client_factory.open_search_client.indices.exists(index=index_name):
            self.client_factory.open_search_client.indices.delete(index=index_name)
            logger.info(f"🗑️Deleted existing index: {index_name}")

        logger.info(f"Creating The following Index: {index_name}")
        self.client_factory.open_search_client.indices.create(index=index_name, body=VEHICLE_INDEX_SCHEMA)

    def load_docs_streaming(self, file_path: str):
        """
        Streams data via generator, converting CSV rows to indexable documents.

        Ideal for when catalog size increases to account for vehicle trim/additional information,
        as catalog will grow exponentially. Not needed for now but still choosing to use over bulk_load

        """
        success_count = 0
        failure_count = 0

        for ok, response in helpers.streaming_bulk(
                self.client_factory.open_search_client,
                self._csv_to_doc_generator(file_path),
                chunk_size=5,
                raise_on_error=False
        ):
            if ok:
                success_count += 1
            else:
                failure_count += 1

            logger.info(f"✅ Loaded {success_count} documents")
            if failure_count:
                logger.error(f"❌ Failed: {failure_count} documents")

    def load_documents_bulk(self, index_name: str):
        """
        Load all documents  into OpenSearch using bulk insert.

        Works fine for now, as our data set is at most a couple hundred rows.

        In a real world scenario use the #load_docs_streaming
        """
        if not self.vehicle_catalog_items:
            logger.error("No vehicles loaded. Run read_csv() first!")
            return

        docs = []
        for vehicle in self.vehicle_catalog_items:
            vehicle_catalog_document = {
                "_index": index_name,
                "_source": {
                    MODELS: vehicle.models,
                    MAKE: vehicle.make
                }
            }
            docs.append(vehicle_catalog_document)

        success, failed = helpers.bulk(self.client_factory.open_search_client, docs, refresh='wait_for')
        if success:
            logger.info(f"Successfully loaded {len(docs)} into index")
        else:
            logger.error(f"Failed to load  {len(docs)} into index")

    def _read_csv(self, filepath:str):
        """
        For Bulk Loading ONLY!
        """
        with open(filepath, mode = 'r') as file:
            vehicle_catalog_file = csv.DictReader(file)

            for row in vehicle_catalog_file:
                make = row[MAKE]
                models = row[MODELS]
                self.vehicle_catalog_items.append(MakeModel(make = make, models = ast.literal_eval(models)))
        return self.vehicle_catalog_items

    def verify_index(self, index_name: str):
        """
        Index Creation Sanity Check

        THIS IS NOT A SUBSTITUTE FOR INDEX VALIDATION UNIT TESTS

        """
        open_search_client = self.client_factory.open_search_client

        # Check if index exists
        if open_search_client.indices.exists(index=index_name):
            print(f"✅ Index '{index_name}' exists!")

            # Get index stats
            stats = open_search_client.indices.stats(index=index_name)
            doc_count = stats['indices'][index_name]['total']['docs']['count']
            print(f"📊 Documents in index: {doc_count}")

            # Get index mappings
            mappings = open_search_client.indices.get_mapping(index=index_name)
            print(f"📋 Index mappings:")
            print(f"   Properties: {list(mappings[index_name]['mappings']['properties'].keys())}")

        else:
            print(f"❌ Index '{index_name}' does NOT exist")


    def _csv_to_doc_generator(self, file_path: str):
        with open(file_path, mode='r') as file:
            vehicle_catalog_file = csv.DictReader(file)

            for vehicle_information in vehicle_catalog_file:
                models_list = ast.literal_eval(vehicle_information[MODELS])
                for model in models_list:
                    yield {
                        "_index": INDEX_NAME,
                        "_source": {
                            "make": vehicle_information[MAKE],
                            "model": model  # Singular, not array
                        }
                    }