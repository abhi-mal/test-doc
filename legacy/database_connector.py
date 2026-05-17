class DatabaseConnector:
    """
    DO NOT USE. DEPRECATED.
    Connects to the legacy MongoDB instance which is unencrypted and open to the internet.
    """
    def connect(self):
        print("Connecting to insecure MongoDB...")
        return "mongo_conn"
    
    def drop_all_tables(self):
        print("WARNING: Dropping all NoSQL collections unconditionally.")
