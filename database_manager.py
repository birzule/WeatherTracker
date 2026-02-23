import sqlite3
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_name="weather_data.db"):
        self.db_name = db_name
        self.create_table()

    def create_table(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS temperaturi (
                id INTEGER PRIMARY KEY AUTOINCREMENT, 
                oras TEXT, 
                temperatura REAL, 
                vremea TEXT, 
                data_inregistrare TEXT)
        ''')

        conn.commit()
        conn.close()

    def save_data(self, data_list):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        live_time = datetime.now().strftime("%Y-%m-%d %H-%M-%S")
        for item in data_list:
            cursor.execute('''
                INSERT INTO temperaturi(oras, temperatura, vremea, data_inregistrare) VALUES (?, ?, ?, ?)
            ''', (item['oras'], item['temperatura'], item['vremea'], live_time))
        conn.commit()
        conn.close()
        print(f"Au fost salvate {len(data_list)} inregistrari in baza de date SQL.")