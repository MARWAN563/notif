import sqlite3
import time

class StateManager:
    def __init__(self, db_path='monitor_state.db'):
        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()
        self._create_tables()

    def _create_tables(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS state (
                key TEXT PRIMARY KEY,
                value TEXT
            )
        ''')
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS notifications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                message_id TEXT NOT NULL,
                alert_type TEXT NOT NULL,
                timestamp REAL NOT NULL
            )
        ''')
        self.conn.commit()

    def get_last_checked_timestamp(self):
        self.cursor.execute("SELECT value FROM state WHERE key = 'last_checked_timestamp'")
        row = self.cursor.fetchone()
        if row:
            return float(row[0])
        return None

    def update_last_checked_timestamp(self, timestamp):
        self.cursor.execute("REPLACE INTO state (key, value) VALUES (?, ?)", ('last_checked_timestamp', str(timestamp)))
        self.conn.commit()

    def log_notification(self, message_id, alert_type):
        self.cursor.execute("INSERT INTO notifications (message_id, alert_type, timestamp) VALUES (?, ?, ?)",
                            (message_id, alert_type, time.time()))
        self.conn.commit()

    def was_notification_sent(self, message_id):
        self.cursor.execute("SELECT id FROM notifications WHERE message_id = ?", (message_id,))
        return self.cursor.fetchone() is not None

    def close(self):
        self.conn.close()
