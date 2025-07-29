import MySQLdb

# MySQL connection details
DB_HOST = 'localhost'
DB_PORT = 3306
DB_USER = 'root'
DB_PASSWORD = 'rootpassword'
DB_NAME = 'budjet_planning_assistant'

def get_db_connection():
    conn = MySQLdb.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        passwd=DB_PASSWORD,
        db=DB_NAME
    )
    return conn

# Example usage:
# conn = get_db_connection()
# cursor = conn.cursor()
# cursor.execute('SELECT 1')
# print(cursor.fetchone())
# conn.close() 