import pyodbc

server = 'dist-6-505.uopnet.plymouth.ac.uk'
database = 'your_database_name'
username = 'your_username'
password = 'your_password'
driver = '{ODBC Driver 17 for SQL Server}'


conn_str = (
    f'DRIVER={driver};'
    f'SERVER={server};'
    f'DATABASE={database};'
    f'UID={username};'
    f'PWD={password};'
    'Encrypt=Yes;'
    'TrustServerCertificate=Yes;'
    'Connection Timeout=30;'
    'Trusted_Connection=No'
)

conn = pyodbc.connect(conn_str)

cursor = conn.cursor()

# Create a table
cursor.execute('''
CREATE TABLE users (
id INT PRIMARY KEY,
name NVARCHAR(50),
age INT
)
''')

# Insert data
cursor.execute('INSERT INTO users (id, name, age) VALUES(?, ?, ?)', (1, 'Alice', 30))
cursor.execute('INSERT INTO users (id, name, age) VALUES(?, ?, ?)', (2, 'Bob', 25))


# Commit the transaction
conn.commit()

cursor.execute('SELECT * FROM users')
rows = cursor.fetchall()

for row in rows:
    print(row)


cursor.execute('DROP TABLE users')
conn.commit()

conn.close()
