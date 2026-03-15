import sqlite3
from .fields import *

con = sqlite3.connect("database.db")
cur = con.cursor()


# Models
class Model:
    def __init__(self):
        self.table_name = self.__class__.__name__.lower()
        self.query = f"CREATE TABLE {self.table_name}(\nid INTEGER PRIMARY KEY AUTOINCREMENT UNIQUE NOT NULL,\n"
    
    def save(self):
        for key, value in self.__class__.__dict__.items():
            if '_' not in key:
                q = f'{key} {value.get_query()}'
                self.query += q + ',\n'
        self.query += ');'
        index = self.query.rfind(",")
        if index != -1:
            self.query = self.query[:index] + self.query[index+1:]
        print(f"\n{self.query}\n")
        try:
            res = cur.execute(self.query)
            con.commit()
        except:
            print("Syntax error. Deleting current table. Run one more.")
            cur.execute(f"DROP TABLE {self.table_name};")

    def get(self,d_attr,attr):
        try:
            d_attr = str(d_attr)
            attr = str(attr)
            res = cur.execute(f"SELECT * FROM {self.table_name} WHERE {d_attr} = '{attr}'")
            return res.fetchone()
        except:
            print(f"Could not get {d_attr} with {attr} from {self.table_name}")
            return None
        
    def all(self):
        try:
            res = cur.execute(f"SELECT * FROM {self.table_name}")
            return res.fetchall()
        except:
            print(f"Could not get from {self.table_name}")
            return None
        

# init

def create_table(all_models = []):
    print("Creating table ...")
    try:
        if len(all_models) > 0:
            for i in all_models:
                i().save()
    except:
        print("Could not create tables. Syntax error or you already have this table")