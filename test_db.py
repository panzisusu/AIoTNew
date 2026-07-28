import sqlite3

def test_db():
    conn = sqlite3.connect('aiotdb.db')
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print("Tables in aiotdb.db:", tables)
    
    cursor.execute("SELECT * FROM sensors ORDER BY id DESC LIMIT 5;")
    rows = cursor.fetchall()
    print("Latest 5 records from sensors table:")
    for row in rows:
        print(row)
    conn.close()

if __name__ == "__main__":
    test_db()
