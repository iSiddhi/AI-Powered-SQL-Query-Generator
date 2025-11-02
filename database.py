import sqlite3

# create a new database connection
connection = sqlite3.connect('student.db')

# create a new cursor
cursor = connection.cursor()

# create a new table with the name STUDENT
create_table_query = """
CREATE TABLE IF NOT EXISTS STUDENT(
    NAME VARCHAR(25),
    COURSE VARCHAR(25),
    SECTION VARCHAR(25),
    MARKS INT
);
"""

cursor.execute(create_table_query)

# INSERT DATA INTO THE TABLE
sql_query = """INSERT INTO STUDENT (NAME, COURSE, SECTION, MARKS) VALUES (?, ?, ?, ?)"""
values = [
    ('SIDDHI', 'AI-ML', 'A', 95),
    ('JOHN', 'DATA-SCIENCE', 'A', 85),
    ('DOE', 'AI-ML', 'A', 75),
    ('JANE', 'AI-ML', 'B', 65),
    ('SMITH', 'DATA-SCIENCE', 'A', 55),
    ('WILLIAMS', 'DATA-SCIENCE', 'B', 45),
    ('BROWN', 'AI-ML', 'A', 35),
    ('JONES', 'AI-ML', 'B', 25),
    ('GARCIA', 'DATA-SCIENCE', 'A', 15),
    ('MILLER', 'AI-ML', 'A', 5),
    ('DAVIS', 'AI-ML', 'A', 0)
]

cursor.executemany(sql_query, values)
connection.commit()

data=cursor.execute("SELECT * FROM STUDENT")

for row in data:
    print(row)
if connection:
    connection.close()




