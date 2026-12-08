import sqlite3

class DbConnector:
    DB_NAME = "/home/student/DEV/eclipse-workspace--PyDev/venv-flask-common/practice-MVC-session/db/MVC-session.db"

    def __init__(self):
        self.connection = sqlite3.connect(self.DB_NAME)
        self.cursor = self.connection.cursor()

    def commit(self):
        self.connection.commit()

    def close(self):
        self.connection.close()