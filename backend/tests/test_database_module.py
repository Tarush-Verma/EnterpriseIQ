from app.core.database import get_db_connection

try:
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT current_database(), current_user;")
            result = cur.fetchone()

            print("Database module working!")
            print("Database:", result[0])
            print("User:", result[1])

except Exception as e:
    print("Database module failed:", e)
