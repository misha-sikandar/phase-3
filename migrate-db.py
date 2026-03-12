import psycopg2
import os
from dotenv import load_dotenv

# Load env from backend folder
load_dotenv("backend/.env")

DATABASE_URL = os.getenv("DATABASE_URL")

print("Connecting to Neon database...")
try:
    conn = psycopg2.connect(DATABASE_URL)
    cursor = conn.cursor()
    
    # Check existing tables
    cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public' AND table_name IN ('tasks', 'conversations', 'messages');")
    tables = cursor.fetchall()
    
    print(f"Found {len(tables)} tables: {[t[0] for t in tables]}")
    
    if len(tables) < 3:
        print("\nRunning migration...")
        
        # Read migration SQL
        with open("backend/src/core/migrations/001_initial_schema.sql", "r") as f:
            migration_sql = f.read()
        
        # Execute migration
        cursor.execute(migration_sql)
        conn.commit()
        
        # Verify
        cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public' AND table_name IN ('tasks', 'conversations', 'messages');")
        tables = cursor.fetchall()
        print(f"\nSUCCESS! Tables created: {[t[0] for t in tables]}")
    else:
        print("\nAll tables already exist!")
    
    cursor.close()
    conn.close()
    
except Exception as e:
    print(f"\nERROR: {e}")
    import traceback
    traceback.print_exc()
