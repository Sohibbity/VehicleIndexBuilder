from opensearchpy import OpenSearch


def test_connection():
    """Test OpenSearch connection"""
    try:
        # Create client (no auth needed since we disabled security)
        client = OpenSearch(
            hosts=[{'host': 'localhost', 'port': 9200}],
            use_ssl=False
        )

        # Ping the cluster
        if client.ping():
            print("✅ Successfully connected to OpenSearch!")
        else:
            print("❌ OpenSearch is not responding")
            return False

        # Get cluster info
        info = client.info()
        print(f"\n📊 Cluster Info:")
        print(f"   Cluster Name: {info['cluster_name']}")
        print(f"   Version: {info['version']['number']}")

        # Get cluster health
        health = client.cluster.health()
        print(f"\n💚 Cluster Health:")
        print(f"   Status: {health['status']}")
        print(f"   Number of Nodes: {health['number_of_nodes']}")

        return True

    except Exception as e:
        print(f"❌ Error: {e}")
        return False


if __name__ == "__main__":
    test_connection()