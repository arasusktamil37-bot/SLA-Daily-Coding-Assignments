
import mysql.connector

try:
    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password"
    )

    print("Database Connected Successfully!")

    cursor = con.cursor()

    cursor.execute("SHOW DATABASES")

    for db in cursor:
        print(db)

    con.close()

except mysql.connector.Error as e:
    print("Error:", e)
