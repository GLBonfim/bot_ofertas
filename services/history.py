import sqlite3
from pathlib import Path


class HistoryService:

    def __init__(self):

        Path("data").mkdir(exist_ok=True)

        self.conn = sqlite3.connect("data/history.db")

        self.cursor = self.conn.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS published (

            url TEXT PRIMARY KEY

        )
        """)

        self.conn.commit()

    def already_posted(self, url):

        self.cursor.execute(

            "SELECT url FROM published WHERE url=?",

            (url,)
        )

        return self.cursor.fetchone() is not None

    def save(self, url):

        self.cursor.execute(

            "INSERT OR IGNORE INTO published VALUES (?)",

            (url,)
        )

        self.conn.commit()