VEHICLE_INDEX_SCHEMA = {
    'settings': {
        'number_of_shards': 1,
        'number_of_replicas': 0
    },
    'mappings': {
        'properties': {
            'make': {
                'type': 'keyword'  # EXACT ONLY - no fuzzy needed
            },
            'models': {
                'type': 'text',  # FUZZY MATCHING - this is what we need
                'analyzer': 'standard'
            }
        }
    }
}

# Index Doc Schema
MAKE = 'make'
MODELS = 'models'