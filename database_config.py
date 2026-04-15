# With psycopg2
import psycopg2

# 1. Configuration Details - Change out the values with your own for the DB
DB_CONFIG = {
    "host": "database-1.cejs4as2on6c.us-east-1.rds.amazonaws.com",
    "database": "postgres",
    "user": "postgres",
    "password": "TirZe1stztb3Vk3lux3K",
    "port": "5432"
}

def get_connection():
    try:
        connection = psycopg2.connect(**DB_CONFIG)
        return connection
    except Exception as error:
        print(f"Error connecting to database: {error}")
        return None


# 2. Connection Test
if __name__ == "__main__":
    print("Connecting to AWS RDS...")
    conn = get_connection()

    if conn:
        print("Connection successful!")
        cur = conn.cursor()
        cur.execute("SELECT version();")
        db_version = cur.fetchone()
        print(f"Database version: {db_version}")

        cur.close()
        conn.close()
    else:
        print("Connection failed.")