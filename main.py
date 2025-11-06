import mysql.connector
from mysql.connector import Error

def create_connection():

    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='iptect2'
        )

        if connection.is_connected():
            db_info = connection.get_server_info()
            print(f"Successfully connected to MySQL server version {db_info} \n")

            return connection
    except Error as e:
            print(f"Error while connected to MySQL server version {db_info} \n")
            return None

def create_table(connection):

    try:
        cursor = connection.cursor()

        create_table_query = """
        CREATE TABLE IF NOT EXISTS user (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(225) NOT NULL,
            age INT NOT NULL,
            adress VARCHAR(225) NOT NULL,
            phone INT NOT NULL,
            email VARCHAR(225) NOT NULL,
            Job Title VARCHAR(225) NOT NULL,
            Professional Summary VARCHAR(225),
            Experience VARCHAR(225) NOT NULL,
            Education VARCHAR(225) NOT NULL,
            Skills VARCHAR(225) NOT NULL
            ) 
            """

        cursor.execute(create_table_query)
        connection.commit()
        print("Table 'user' created successfully \n")
        cursor.close()
        cursor.close()
    except Error as e:
        print(f"Error creating table: {e}")

def get_user_input():

    """
    GET user input from Terminal

    """

    print("="*40)
    print("Enter User Information")
    print("="*40)

    name = input("Enter name: ").strip()

    while True:
        try:
            age=int(input("Enter age: "))
            break
        except ValueError:
            print("Please Enter a valid number for age")
        
    adress = input("Adress: ").strip()
    while True:
        try:
            phone=int(input("Enter Phone Number: "))
            break
        except ValueError:
            print("Please Enter a Phone Number only")
    email = input("Enter your Email Adress: ").strip()
    jobtitle = input("Enter your Job Title: ").strip()
    profsum = input("Enter your Proffesional Summary: ").strip()
    experience = input("Enter your Experience Job Title, Company, Years: ").strip()
    education = input("Enter your Education Degree, Institution,Year").strip()
    skills = input("Enter your Skills e.g., Python, Sql etc.").strip()

    return name, age, adress, phone, email, jobtitle, profsum, experience, education, skills

def insert_user_data(connection, name, age, adress, phone, email, jobtitle, profsum, experience, education, skills):

    try:
        cursor = connection.cursor()

        insert_query = "INSERT Into users (name, age, adress, phone, email, jobtitle, profsum, experience, education, skills VALUES (%s, %s, %s)"
        user_data = (name, age, adress, phone, email, jobtitle, profsum, experience, education, skills)
        
        cursor.execute(insert_query, user_data)
        connection.commit()
        print(f"\n Record Inserted Succesfull for {name} \n")
        cursor.close()
    except Error as e:
        print(f"Error inserting data: {e}")

def retrieve_data(connection):

    try:
        cursor = connection.cursor()

        select_query = "SELECT * FROM users"
        cursor.execute(select_query)

        records = cursor.fetchall()

        if records:
            print("\n" + "=" + 60)
            print("All Users in Database")
            print("=" * 60)
            for record in records:
                print(f"ID: {record[0]}")
                print(f"name: {record[1]}")
                print(f"age: {record[2]}")
                print(f"adress: {record[3]}")
                print(f"phone: {record[4]}")
                print(f"email: {record[5]}")
                print(f"job title: {record[6]}")
                print("-" * 60)
                print(f"profsum: {record[7]}")
                print("-" * 60)
                print(f"experience: {record[8]}")
                print("-" * 60)
                print(f"education: {record[9]}")
                print("-" * 60)
                print(f"skills: {record[10]}")
                print("-" * 60)

            else:
                print("\n No users found in database")

            cursor.close()

    except Error as e:
            print(f"Error retrieve data: {e}")

def close_connection(connection):

    if connection.is_connected():
        connection.close()
        print("MySQL connection is closed")

def main_menu(connection):

    while True:
        print("\n " + "=" *40)
        print("User Management System")
        print("=" * 40)
        print("1.Add new user")
        print("2.View all user")
        print("3.Exit")
        print("=" * 40)

        choice = input("Enter your choce (1-3): ").strip()

        if choice == "1":
            name, age, adress, phone, email, jobtitle, profsum, experience, education, skills = get_user_input()
            insert_user_data(connection, name, age, adress, phone, email, jobtitle, profsum, experience, education, skills)

        elif choice == "2":
            retrieve_data(connection)

        elif choice == "3":
            print("\n Thank you for using the System!")
            break
        else:
            print("\n Invalid choice! Please enter 1,2, or 3")

if __name__ == "__main__" :
    conn = create_connection()
    
    if conn:
        create_table(conn)

        main_menu(conn)

        close_connection(conn)