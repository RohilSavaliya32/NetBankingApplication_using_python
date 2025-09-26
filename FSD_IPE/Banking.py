
import mysql.connector
import random
import time

class Account_Management:
    # set all details in this list
    # -->update value kervanu fix kervu padse
    U_A_M = []

    def __init__(self, full_name, birthdate, email, phone, address, adharcard_number, type, pancard_number, account_number, pin, balance, ifsc, userid, cursor="", connection=""):
        # per employee data store
        self.full_name = full_name
        self.birthdate = birthdate
        self.email = email
        self.phone = phone
        self.address = address
        self.adharcard_number = adharcard_number
        self.type = type
        self.pancard_number = pancard_number
        self.account_number = account_number
        self.pin = pin
        self.balance = balance
        self.ifsc = ifsc
        self.userid = userid
        Account_Management.U_A_M.append(self)
        
        

        # Insert Account Details into Database
        Query1 = f"INSERT INTO account_details (full_name, account_number, type, pin, ifsc, balance,userid) VALUES ('{self.full_name}', {self.account_number}, '{self.type}', '{self.pin}', '{self.ifsc}', '{self.balance}', '{self.userid}')"
        cursor.execute(Query1)
        connection.commit()

        # Insert Account Holder Details into Database
        Query2 = f"INSERT INTO account_holder_details (full_name, email, phone, pancard_number, userid, birthdate, adharcard_number, address) VALUES ('{self.full_name}', '{self.email}', '{self.phone}', '{self.pancard_number}', '{self.userid}', '{self.birthdate}', '{self.adharcard_number}', '{self.address}')"
        cursor.execute(Query2)
        connection.commit()
        
        

        

    def set_details(self):
        print("Creating your Account...")
        # which type account???
        while True:
            ans1 = str(input("Which type of account do you want to create?\nPress 1 for Savings Account\nPress 2 for Current Account\nPress 3 for Joint Account\nEnter your choice: "))
            if ans1 == "1":
                type = "Savings"
                break
            elif ans1 == "2":
                type = "Current"
                break
            elif ans1 == "3":
                type = "Joint"
                break
            else:
                print("Invalid choice. Please try again.")

        # Employee Full Name
        while True:
            full_name = str(input("Insert full name (Format: First_Name Father_Name Last_Name): "))
            if len(full_name.split()) == 3:
                break
            else:
                print("Invalid format. Please try again.")

        # Employee birthdate
        # check user insert valid date
        birthdate = str(input("Insert your birthdate in this format - mm/dd/yyyy: "))

        # isnert email
        while True:
            email = str(input("Insert your email: "))
            if "@gmail.com" in email:
                break
            else:
                print("Invalid email. Please try again.")

        # Mobile Numeber
        while True:
            phone = str(input("Insert your phone number: "))
            if phone.isdigit() and len(phone) == 10:
                break
            else:
                print("Invalid phone number. Please try again.")

        # address
        address = str(input("Insert your current address: "))

        while True:
            adharcard_number = str(input("Insert your Aadhaar card number: "))
            if adharcard_number.isdigit() and len(adharcard_number) == 12:
                break
            else:
                print("Invalid Aadhaar card number. Please try again.")
        
        # pancard number
        while True:
            pancard_number = str(input("Insert your PAN card number: "))
            if len(pancard_number) == 10 and pancard_number[:5].isalpha() and pancard_number[5:9].isdigit() and pancard_number[-1].isalpha():
                break
            else:
                print("Invalid PAN card number. Please try again.")

        # account_number
        account_number = random.randint(100000000000, 999999999999)

        # pin
        while True:
            pin = int(input("Insert your 4-digit transaction PIN: "))
            Pin = str(pin)
            if Pin.isdigit() and len(Pin) == 4:
                break
            else:
                print("Invalid PIN. Please try again.")
        # balance
        balance = float(int(input("Insert initial balance: ")))

        # ifsc code
        ifsc = random.randint(10000, 99999)

        # userid
        A1 = full_name.split(" ")[0]
        A2 = birthdate.split("/")
        userid = A1 + ''.join(A2)

        # create a passbook
        n = int(input("press 1 for create a passbook otherwise press 2"))
        if n == 1:
            self.Create_passbook(userid)
        else:
            pass

        # set all details in object
        Account_Management(full_name, birthdate, email, phone, address, adharcard_number, type, pancard_number, account_number, pin, balance, ifsc, userid, cursor, connection)
        print("Congrats! Your account has been created successfully.")
       

    def get_account_details(self):
        find = input("Insert user id to fetch account data of user: ")
        for i in Account_Management.U_A_M:
            if i.userid == find:
                print("Account Holder Name: ", i.full_name)
                print("Account Number: ", i.account_number)
                print("Account Type: ", i.type)
                print("Transaction PIN: ", i.pin)
                print("IFSC Code: ", i.ifsc)
                print("Balance: ", i.balance)

    def Create_passbook(self,id):
        #create a employee name database
      query = f"CREATE TABLE `{id}` (No INT PRIMARY KEY AUTO_INCREMENT, Date DATE NOT NULL, Time TIME NOT NULL,  C_A_Number VARCHAR(50) NOT NULL, Current_Amount DECIMAL(15,2) NOT NULL, update_Amount varchar(50) NOT NULL);"
      cursor.execute(query)
      connection.commit()
    
    def update_database(self,cursor,connection):
        find = input("Insert user id to update data of user: ")
        while True:
            print("-" * 50)
            print("Press 1 to update name")
            print("Press 2 to update birthdate")
            print("Press 3 to update email")
            print("Press 4 to update phone number")
            print("Press 5 to update address")
            print("Press 6 to exit")
            print("-" * 50)
            n = int(input("Insert valid choice: "))
            if n == 1:
                while True:  
                    full_name = input("Insert full name (Format: First_Name Father_Name Last_Name): ")
                    if len(full_name.split()) == 3:

                        update_query = "UPDATE account_details SET full_name = %s WHERE userid = %s"
                        cursor.execute(update_query, (full_name, find))
                        connection.commit()

                        update_query = "UPDATE account_holder_details SET full_name = %s WHERE userid = %s"
                        cursor.execute(update_query, (full_name, find))
                        connection.commit()
                        print("--->Name updated successfully!<---")
                        break 
                    else:
                        print("Invalid format. Please try again.")

            elif n == 2:
                while True:
                    birthdate = input("Enter birthdate (mm/dd/yyyy): ")
                    if len(birthdate) == 10 and birthdate[2] == '/' and birthdate[5] == '/':
                        month, day, year = birthdate.split('/')

                        if month.isdigit() and day.isdigit() and year.isdigit():
                            month, day, year = int(month), int(day), int(year)

                            if 1 <= month <= 12 and 1 <= day <= 31 and year >= 1000:
                                if month in {4, 6, 9, 11} and day > 30:
                                    print("Invalid Birthdate! This month has only 30 days.")
                                elif month == 2 and day > 29:
                                    print("Invalid Birthdate! February has only 28 or 29 days.")
                                else:
                                    print("Valid Birthdate!")

                                    update_query = "UPDATE account_holder_details SET birthdate = %s WHERE userid = %s"
                                    cursor.execute(update_query, (birthdate, find))
                                    connection.commit()

                                    print("--->Birthdate updated successfully!<---")
                                    break
                            else:
                                print("Invalid Birthdate! Out of range values.")
                        else:
                            print("Invalid Birthdate! Use only numbers.")
                    else:
                        print("Invalid Birthdate! Use format mm/dd/yyyy.")

            elif n == 3:
                while True:
                    email = input("Insert your email: ")
                    if "@gmail.com" in email:
                        update_query = "UPDATE account_holder_details SET email = %s WHERE userid = %s"
                        cursor.execute(update_query, (email, find))  
                        connection.commit()
                        print("Email updated successfully!")
                        break
                    else:
                        print("Invalid email. Please try again.")

            elif n == 4:
                while True:
                    phone = input("Insert your phone number: ")
                    if phone.isdigit() and len(phone) == 10:
                        update_query = "UPDATE account_holder_details SET phone = %s WHERE userid = %s"
                        cursor.execute(update_query, (phone, find))
                        connection.commit()
                        print("Phone number updated successfully!")
                        break
                    else:
                        print("Invalid phone number. Please try again.")

            elif n == 5:
                address = input("Insert your current address: ")
                update_query = "UPDATE account_holder_details SET address = %s WHERE userid = %s"
                cursor.execute(update_query, (address, find))
                connection.commit()
                print("Address updated successfully!")
                break

            elif n == 6:
                print("Exiting update menu.")
                break

            else:
                print("Please insert a valid choice.")



    def get_account_holder_details(self):
        find = input("Insert user id to fetch account holder data: ")
        for i in Account_Management.U_A_M:
            if i.userid == find:
                print("Account Holder Name: ", i.full_name)
                print("Email ID: ", i.email)
                print("Phone Number: ", i.phone)
                print("PAN Card Number: ", i.pancard_number)
                print("User ID: ", i.userid)
                print("Birthdate: ", i.birthdate)
                print("Aadhaar Number: ", i.adharcard_number)
                print("Address: ", i.address)

    # special method cretaed
    def update(self):
        find = input("Insert user id to update data of user: ")
        for i in Account_Management.U_A_M:
            if i.userid == find:
                while True:
                    print("-" * 50)
                    print("Press 1 to update name")
                    print("Press 2 to update birthdate")
                    print("Press 3 to update email")
                    print("Press 4 to update phone number")
                    print("Press 5 to update address")
                    print("Press 6 to exit")
                    n = int(input("Insert valid choice: "))
                    if n == 1:
                        while True:
                            full_name = input("Insert full name (Format: First_Name Father_Name Last_Name): ")
                            # add Query to update data
                            if len(full_name.split()) == 3:
                                A1 = full_name.split(" ")[0]
                                A2 = i.birthdate.split("/")
                                i.userid = A1 + ''.join(A2)
                                i.full_name = full_name
                                break
                            else:
                                print("Invalid format. Please try again.")
                    elif n == 2:
                        birthdate = input("Insert your birthdate in this format - mm/dd/yyyy: ")
                        A1 = i.full_name.split(" ")[0]
                        A2 = birthdate.split("/")
                        i.userid = A1 + ''.join(A2)
                        i.birthdate = birthdate
                    elif n == 3:
                        while True:
                            email = input("Insert your email: ")
                            if "@gmail.com" in email:
                                i.email = email
                                break
                            else:
                                print("Invalid email. Please try again.")
                    elif n == 4:
                        while True:
                            phone = input("Insert your phone number: ")
                            if phone.isdigit() and len(phone) == 10:
                                i.phone = phone
                                break
                            else:
                                print("Invalid phone number. Please try again.")
                    elif n == 5:
                        address = input("Insert your current address: ")
                        i.address = address
                    elif n == 6:
                        break
                    else:
                        print("Please insert a valid choice.")

    def fetch_employee(self):
        for i, employee in enumerate(Account_Management.U_A_M, 1):
            print(f"Employee {i}:")
            print("Account Holder Name: ", employee.full_name)
            print("Email ID: ", employee.email)
            print("Phone Number: ", employee.phone)
            print("PAN Card Number: ", employee.pancard_number)
            print("User ID: ", employee.userid)
            print("Birthdate: ", employee.birthdate)
            print("Aadhaar Number: ", employee.adharcard_number)
            print("Address: ", employee.address)
            print("Account Number: ", employee.account_number)
            print("Account Type: ", employee.type)
            print("Transaction PIN: ", employee.pin)
            print("IFSC Code: ", employee.ifsc)
            print("Balance: ", employee.balance)

connection = mysql.connector.connect(host="localhost", user="root", password="", database="rohil")
cursor = connection.cursor()

A = Account_Management(
    "demo demo demo",
    "04/25/2005",
    "demo54@gmail.com",
    "9428193964",
    "demodemodemo demo demo",
    "544332547698",
    "Savings",
    "RNUPS2345R",
    123456789012,
    "0000",
    500000,
    "IFSC00000",
    "demo1234",
    cursor,
    connection
)

while True:
    print("-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-")
    print()
    print("Press 1 for New Account")
    print("Press 2 for Show Details of Account Holder")
    print("Press 3 for Show Details of Account")
    print("Press 4 for Update")
    print("Press 5 for Fetch all Users")
    print("press 6 for update in database")
    print("Press 7 for Exit")
    print()
    print("-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-")
    
    n = int(input("Enter your choice: "))
    if n == 1:
        A.set_details()
    elif n == 2:
        A.get_account_holder_details()
    elif n == 3:
        A.get_account_details()
    elif n == 4:
        A.update()
    elif n == 5:
        A.fetch_employee()
    elif n == 6:
        A.update_database(cursor,connection)
    elif n == 7:
        print("Good Bye!")
        break
    else:
        print("Insert a valid choice.")
