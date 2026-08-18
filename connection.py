import mysql.connector


try:
    # Connect to MySQL database

    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Jigar@2007",
        database="School"
    )

    cursor = con.cursor()


    # INSERT - Add a new student

    insert_query = (
        "INSERT INTO Students (Name, Age, Course) "
        "VALUES (%s, %s, %s)"
    )

    cursor.execute(insert_query, ("Jigar", 22, "Python"))
    con.commit()

    print(f"Inserted {cursor.rowcount} record(s).")


    # UPDATE - Update student information

    update_query = (
        "UPDATE Students SET Course = %s "
        "WHERE Name = %s"
    )

    cursor.execute(update_query, ("Data Science", "Jigar"))
    con.commit()

    print(f"Updated {cursor.rowcount} record(s).")


    # SELECT - Retrieve student records

    cursor.execute("SELECT * FROM Students")

    results = cursor.fetchall()

    print("\nStudent Records:")

    for row in results:
        print(row)


    # DELETE - Delete a student

    delete_query = (
        "DELETE FROM Students "
        "WHERE Name = %s"
    )

    cursor.execute(delete_query, ("Jigar",))
    con.commit()

    print(f"Deleted {cursor.rowcount} record(s).")


except mysql.connector.Error as err:
    print(f"Database Error: {err}")


finally:
    if "con" in locals() and con.is_connected():
        cursor.close()
        con.close()

        print("Database connection closed.")