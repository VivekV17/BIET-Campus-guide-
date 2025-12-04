
import os
import sys
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

sys.stdout = open('db_check_output.txt', 'w')
sys.stderr = sys.stdout

load_dotenv()

# Try the other URL
database_url = "mysql+pymysql://campus_user:StrongPassword123!@127.0.0.1:3306/campus_db"
print(f"Connecting to: {database_url}")

try:
    engine = create_engine(database_url)
    with engine.connect() as connection:
        print("Connected successfully.")
        result = connection.execute(text("SELECT * FROM locations"))
        locations = result.fetchall()
        print(f"Found {len(locations)} locations:")
        for loc in locations:
            print(loc)
except Exception as e:
    print(f"Error: {e}")
