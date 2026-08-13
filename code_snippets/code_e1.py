class MySQLDatabase:
    def connect(self):
        print("Connecting to MySQL database.")

class DataAccess:
    def __init__(self):
        # Direct dependency on MySQLDatabase
        self.db = MySQLDatabase()

    def fetch_data(self):
        self.db.connect()
        print("Fetching data from MySQL database.")

if __name__ == '__main__':
    data_access = DataAccess()
    data_access.fetch_data()