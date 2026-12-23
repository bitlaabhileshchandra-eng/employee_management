from db import connection

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    emp_id INTEGER NOT NULL,
    name VARCHAR(100) NOT NULL,
    department VARCHAR(100) NOT NULL,
    salary NUMERIC(10,2) NOT NULL,
    mob VARCHAR(15) PRIMARY KEY
)
""")

connection.commit()

print("Employees table created successfully!")

cursor.close()
connection.close()