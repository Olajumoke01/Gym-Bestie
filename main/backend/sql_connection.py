import psycopg2 
from main.backend.config import config

class Databaseconnecter:
    """ Connect to the PostgreSQL database server """ 
    
    def __init__(self, filename='database.ini'):
        self.filename = filename
    
    def __enter__(self):
        try:
            params = config(filename=self.filename)
            self.conn = psycopg2.connect(**params)
            return self
        except Exception as error:
            print(f"Error connecting to database: {error}")
            raise
        
    def execute(self, query, vars=None):
        try: 
            self.cur = self.conn.cursor()
            self.result = self.cur.execute(query, vars)
            return self.result
        except Exception as error:
            print(f"Error executing query: {error}")
            raise
    
    def execute_commit(self, query, vars=None):
        self.execute(query, vars)
        self.conn.commit()

    def execute_fetch(self, query, vars=None):
        self.execute(query, vars)
        self.conn.commit()
        result = self.cur.fetchall()
        return result

    def __exit__(self, exc_type, exc_value, exc_traceback):
        try:
            if self.cur:
                self.cur.close()
        except Exception as error:
            print(f"Error closing cursor: {error}")
        self.conn.close()

