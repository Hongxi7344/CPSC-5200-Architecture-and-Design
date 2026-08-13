from abc import ABC, abstractmethod

# Abstract interface (abstraction) for database connection
class Database(ABC):
    @abstractmethod
    def connect(self):
        pass

# Low-level module: MySQLDatabase implements the Database interface
class MySQLDatabase(Database):
    def connect(self):
        print("Connecting to MySQL database.")

# Low-level module: PostgreSQLDatabase implements the Database interface
class PostgreSQLDatabase(Database):
    def connect(self):
        print("Connecting to PostgreSQL database.")

# High-level module: Depends on the Database abstraction, not a specific implementation
class DataAccess:
    def __init__(self, db: Database):
        self.db = db  # Depend on abstraction

    def fetch_data(self):
        self.db.connect()
        print("Fetching data from the database.")

if __name__ == '__main__':
    mysql_db = MySQLDatabase()
    data_access = DataAccess(db=mysql_db)
    data_access.fetch_data()

    postgres_db = PostgreSQLDatabase()
    data_access = DataAccess(db=postgres_db)
    data_access.fetch_data()