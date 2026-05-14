import sqlite3

# Connect database
conn = sqlite3.connect("users.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    username TEXT,
    password TEXT
)
""")

# Insert sample user
cursor.execute("INSERT INTO users VALUES('admin', '1234')")
conn.commit()

# User input
username = input("Enter username: ")
password = input("Enter password: ")

# Vulnerable query
cursor.execute(
    "SELECT*FROM users WHERE username=? AND password=?",(username,password
    )
 )
result = cursor.fetchone()

if result:
    print("Login Successful")
else:
    print("Invalid Login")

conn.close()