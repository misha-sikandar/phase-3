"""
Database migration script
Run this to create tables in Neon PostgreSQL
"""

import psycopg2
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# Read migration SQL file
with open("src/core/migrations/001_initial_schema.sql", "r") as f:
    migration_sql = f.read()

try:
    # Connect to database
    print("Connecting to database...")
    conn = psycopg2.connect(DATABASE_URL)
    conn.autocommit = False
    cursor = conn.cursor()
    
    # Execute migration
    print("Running migration...")
    cursor.execute(migration_sql)
    
    # Commit changes
    conn.commit()
    print("✅ Migration completed successfully!")
    
    # Verify tables
    cursor.execute("""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public' 
        AND table_name IN ('tasks', 'conversations', 'messages')
        ORDER BY table_name;
    """)
    
    tables = cursor.fetchall()
    print("\n📊 Tables created:")
    for table in tables:
        print(f"  - {table[0]}")
    
    cursor.close()
    conn.close()
    
except Exception as e:
    print(f"❌ Error: {e}")
    if 'conn' in locals():
        conn.rollback()
