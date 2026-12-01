
from flask import Flask
import mysql.connector
import os
import time

app = Flask(__name__)

# Database configuration from environment variables
DB_HOST = os.getenv("DB_HOST", "mysql-db")
DB_USER = os.getenv("DB_USER", "appuser")
DB_PASSWORD = os.getenv("DB_PASSWORD", "AppPass123")
DB_NAME = os.getenv("DB_NAME", "devopsdb")

def get_db_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )

@app.route('/')
def home():
    return "Flask application is running successfully!"

@app.route('/db')
def database():
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM employees")
        records = cursor.fetchall()

        cursor.close()
        connection.close()

        return {
            "message": "Successfully connected to MySQL!",
            "employees": records
        }

    except Exception as e:
        return {"error": str(e)}, 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
