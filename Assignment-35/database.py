
import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")


def get_conn():
    if not DATABASE_URL:
        raise ValueError("DATABASE_URL is missing in .env file")

    return psycopg.connect(DATABASE_URL)


if __name__ == "__main__":
    try:
        with get_conn() as conn:
            print("Database connected successfully!")

            with conn.cursor() as cur:
                cur.execute("SELECT version();")
                result = cur.fetchone()
                print("PostgreSQL Version:", result[0])

    except Exception as error:
        print("Database connection failed:", error)
