import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

print("Connecting to database...")
try:
    conn = psycopg2.connect(DATABASE_URL)
    cursor = conn.cursor()
    
    # Check tables
    cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public' AND table_name IN ('tasks', 'conversations', 'messages');")
    tables = cursor.fetchall()
    
    if len(tables) == 3:
        print("SUCCESS: All tables exist!")
        print("Tables found:", [t[0] for t in tables])
    else:
        print("WARNING: Some tables missing. Found:", [t[0] for t in tables])
        print("Running migration...")
        
        # Read and run migration
        with open("src/core/migrations/001_initial_schema.sql", "r") as f:
            migration_sql = f.read()
        
        cursor.execute(migration_sql)
        conn.commit()
        print("SUCCESS: Migration completed!")
    
    cursor.close()
    conn.close()
    
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()
