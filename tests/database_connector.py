class DatabaseConnector:
    """
    Mock connector for unit tests. Does not connect to any real database.
    """
    def connect(self):
        return "mock_conn_str"
    
    def trigger_mock_failure(self):
        raise Exception("Mock failure triggered for testing")
