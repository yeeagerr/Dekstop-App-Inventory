import mysql.connector

class Database:
    def __init__(self):
        self.mydb = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="db_warehouse"
        )
        self.cursor = self.mydb.cursor()
        print("Database terkoneksi wei")

    def run(self, query, params=None, commit=False):
        self.cursor.execute(query, params)
        if commit:
            self.mydb.commit()
        return self.cursor

    # def close(self):
    #     self.cursor.close()
    #     self.mydb.close()
