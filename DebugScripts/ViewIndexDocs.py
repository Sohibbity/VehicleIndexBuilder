from opensearchpy import OpenSearch

client = OpenSearch(hosts=[{'host': 'localhost', 'port': 9200}], use_ssl=False)

result = client.search(
    index='vehicle_catalog_index',
    body={'query': {'match_all': {}}, 'size': 1000}
)

for hit in result['hits']['hits']:
    print(hit['_source'])
    print("---")