import sqlite3


class database:
    def __init__(self):
        self.conn = sqlite3.connect("data/user.db")
    
    def initialize(self):
        self.conn.executescript("""
                                CREATE TABLE IF NOT EXISISTS command_history(
                                id INTEGER PRIMARY KEY,
                                COMMAND TEXT,
                                TIME STAMP DEFAULTdatetim('now')
                                );""")
        self.conn.commit()
    def log_command(self,command):
        self.conn.execute(
            "INSERT INTO command_history (command) VALUES (?)",
            (command,)
        )
        self.conn.commit()
        def close(self):
            self.conn.close()