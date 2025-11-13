## Quick Start
```bash
# Clone repository
git clone https://github.com/Sohibbity/VehicleIndexBuilder
cd VehicleIndexBuilder

# Pull OpenSearch Docker image
docker pull opensearchproject/opensearch:2.9.0

# Start OpenSearch container
docker run -d \
  --name opensearch-node \
  -p 9200:9200 \
  -p 9600:9600 \
  -e "discovery.type=single-node" \
  -e "DISABLE_SECURITY_PLUGIN=true" \
  opensearchproject/opensearch:2.9.0

# Build the vehicle index
python build_index.py
```

## Integration with SuperCarBuyer

This package creates the OpenSearch index required by [SuperCarBuyer](https://github.com/Sohibbity/SuperCarBuyer).

**Setup Order:**
1. Run VehicleIndexBuilder (above) to create the index
   - Note in main make sure to update the Index file directory path to match your local machine 
2. Run /DebugScripts/ViewIndexDocs.py to verify index is populated 
3. Run SuperCarBuyer to query the index 
   - Once index is built, no additional index related setup in SuperCarBuyerPackage is required as hostname and port are shared between both packages
For Example Index File go to /Indexes/SampleIndex.csv
```bash
   cd ../SuperCarBuyer
   python main.py
```

## Stop/Remove Container
```bash
# Stop container
docker stop opensearch-node

# Remove container
docker rm opensearch-node
```

## Future Considerations
- **Dedicated OpenSearch Cluster**: Migrate from local Docker container to a deployed OpenSearch cluster (AWS OpenSearch Service or self-managed EC2 instance) for production scalability and remote access
- **Cloud Deployment**: Enable network-based queries instead of localhost-only operations
- **Multi-node Setup**: Support distributed search across multiple OpenSearch nodes for improved performance
- **API Gateway**: Add REST API layer for external service integration