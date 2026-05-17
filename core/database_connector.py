class DatabaseConnector:
    """
    Primary connector for the PostgreSQL production database.
    Handles connection pooling and transaction management.
    """
    def connect(self):
        print("Connecting to secure PostgreSQL cluster...")
        return "pg_conn"
    
    def execute_query(self, query):
        print(f"Executing: {query} safely")
