import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
print("Connecting to database...")

try:
    conn = psycopg2.connect(DATABASE_URL)
    cursor = conn.cursor()
    
    # Check existing tables
    cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public' ORDER BY table_name;")
    tables = cursor.fetchall()
    
    print("\nAll tables:")
    for t in tables:
        print(f"  - {t[0]}")
    
    # Check if chat tables exist
    chat_tables = ['tasks', 'conversations', 'messages']
    existing = [t[0] for t in tables if t[0] in chat_tables]
    
    print(f"\nChat tables: {existing}/{chat_tables}")
    
    if len(existing) < 3:
        print("\nCreating missing chat tables...")
        with open("src/core/migrations/001_initial_schema.sql", "r") as f:
            sql = f.read()
        cursor.execute(sql)
        conn.commit()
        print("✓ Chat tables created!")
        
        # Verify
        cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public' AND table_name IN ('tasks', 'conversations', 'messages');")
        new_tables = cursor.fetchall()
        print(f"\n✓ Success! Chat tables: {[t[0] for t in new_tables]}")
    else:
        print("\n✓ All chat tables already exist!")
    
    cursor.close()
    conn.close()
    
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()
