import mysql.connector

class Database:
    def __init__(self):
        self.mydb = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="db_warehouse"
        )
        self.cursor = self.mydb.cursor(dictionary=True) 
        print("Database terkoneksi wei")

    def run(self, query, params=None, commit=False):
        self.cursor.execute(query, params)
        if commit:
            self.mydb.commit()
        return self.cursor

    def fetch_all(self, query, params=None):
        self.cursor.execute(query, params)
        return self.cursor.fetchall()   
    
    def fetch_one(self, query, params=None):
        self.cursor.execute(query, params)
        return self.cursor.fetchone()  
