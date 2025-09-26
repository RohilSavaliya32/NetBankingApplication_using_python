import mysql.connector
from datetime import datetime
import random
import time

class TransactionManagement:
    def __init__(self):
        try:
            self.connection = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="rohil"
            )
            self.cursor = self.connection.cursor()
            print("Connected successfully.")
        except mysql.connector.Error as e:
            print(f"Connection Failed: {e}")
            exit()
    
    def check_balance(self):
        account_number = input("Insert Account Number to Fetch Balance: ")
        query = f"SELECT balance FROM account_details WHERE account_number = {account_number}"
        
        try:
            self.cursor.execute(query)
            result = self.cursor.fetchone()
            
            if result:
                print(f"Your Current Balance is: {result[0]}")
            else:
                print("Account not found.")
        except mysql.connector.Error as e:
            print(f"Error executing query: {e}")


    def change_pin(self):
        account_number = input("Insert Account Number: ")
        if not account_number.isdigit():
            print("Invalid Account Number.")
            return

        try:
            query = "SELECT pin FROM account_details WHERE account_number = %s"
            self.cursor.execute(query, (account_number,))
            result = self.cursor.fetchone()

            if not result:
                print("Account not found.")
                return

            pin = result[0]
            print("\n**********")
            print("1. Update PIN using old PIN")
            print("2. Forgot PIN? Reset via OTP")
            choice = input("Enter your choice: ")
            print("**********\n")

            if choice == "1":
                for i in range(3):
                    old_pin = input(f"You have {3 - i} chances left. Enter old PIN: ")
                    if old_pin.isdigit() and int(old_pin) == pin:
                        while True:
                            new_pin = input("Enter a new 4-digit PIN: ")
                            if new_pin.isdigit() and len(new_pin) == 4:
                                break
                            print("Invalid PIN. Please enter a 4-digit number.")

                        update_query = "UPDATE account_details SET pin = %s WHERE account_number = %s"
                        self.cursor.execute(update_query, (new_pin, account_number))
                        self.connection.commit()
                        print("PIN successfully updated!")
                        return
                    else:
                        print("Incorrect PIN.")

                print("Your account is locked for 24 hours. Try again tomorrow.")

            elif choice == "2":
                otp = random.randint(10000, 99999)
                time.sleep(2)
                print(f" OTP sent: {otp}")  # In real apps, send via email/SMS instead

                entered_otp = input("Enter OTP: ")

                if entered_otp.isdigit() and int(entered_otp) == otp:
                    while True:
                        new_pin = input("Enter a new 4-digit PIN: ")
                        if new_pin.isdigit() and len(new_pin) == 4:
                            break
                        print("Invalid PIN. Please enter a 4-digit number.")

                    update_query = "UPDATE account_details SET pin = %s WHERE account_number = %s"
                    self.cursor.execute(update_query, (new_pin, account_number))
                    self.connection.commit()
                    print(" PIN successfully updated!")
                else:
                    print(" Invalid OTP.")

        except mysql.connector.Error as e:
            print(" Database error:", e)

    def deposit(self):
        Account_number = str(input("Insert your account Number: "))
        deposite_amount = int(input("Insert deposite amount: "))

        query = f"SELECT balance, userid FROM account_details WHERE account_number = '{Account_number}'"
        
        balance = None
        userid = None

        try:
            # Fetch Money and UserID
            self.cursor.execute(query)
            result = self.cursor.fetchone()

            if result is None:
                print("Error: Account not found")
                return
            balance, userid = result

        except mysql.connector.Error as e:
            print(f"Something Error 1: {e}")
            return

        print(f"Your current balance is: {balance}")
        print("Processing deposite Money...")
        time.sleep(2)

        # Update balance in Account
        balance += deposite_amount
        print("Money deposite successfully!")
        update_query = f"UPDATE account_details SET balance = {balance} WHERE account_number = '{Account_number}'"
        self.cursor.execute(update_query)
        self.connection.commit()
        print("✅ Balance updated successfully.")

        # Passbook Generation
        time.sleep(2)
        current_datetime = datetime.now()
        current_date = current_datetime.date()
        current_time = current_datetime.strftime('%H:%M:%S')

        # Correct passbook entry: Add positive deposit amount
        query = f"INSERT INTO `{userid}` (Date, Time, C_A_Number, Current_Amount, update_Amount) VALUES (%s, %s, %s, %s, %s);"
        self.cursor.execute(query, (current_date, current_time, Account_number, balance, deposite_amount)) 
        self.connection.commit() 
        print("Successfully recorded transaction in your passbook.")

    def withdraw(self):
        Account_number = str(input("Insert your account Number: "))
        withdraw_amount = int(input("Insert withdraw amount: "))

        query = "SELECT balance, userid FROM account_details WHERE account_number = %s"

        try:
            self.cursor.execute(query, (Account_number,))
            result = self.cursor.fetchone()

            if not result:
                print("Error: Account not found ya phir no result found!")
                return
            
            balance, userid = result  
            print(f"Account found! Current balance: {balance}")

        except mysql.connector.Error as e:
            print(f"Something Error 1: {e}")
            return

        # Withdrawal Process
        print("Processing withdrawal...")
        time.sleep(2)

        try:
            if balance < withdraw_amount:
                print("Insufficient Money in your account!")
                return

            balance -= withdraw_amount
            print(" Money withdrawn successfully!")

            # Balance Update Query
            update_query = "UPDATE account_details SET balance = %s WHERE account_number = %s"
            self.cursor.execute(update_query, (balance, Account_number))
            self.connection.commit()
            print("Balance updated successfully.")

            # Passbook Entry
            time.sleep(2)
            current_datetime = datetime.now()
            current_date = current_datetime.date()
            current_time = current_datetime.strftime('%H:%M:%S')

            query = f"INSERT INTO `{userid}` (Date, Time, C_A_Number, Current_Amount, update_Amount) VALUES (%s, %s, %s, %s, %s);"
            update_amount_value = f"-{withdraw_amount}"  # Ensure it's stored as a string
            self.cursor.execute(query, (current_date, current_time, Account_number, balance, update_amount_value)) 
            self.connection.commit()
            print(" Successfully recorded transaction in your passbook.")

        except mysql.connector.Error as e:
            print(f" Something Error 2: {e}")

def main():
    A = TransactionManagement()
    while True:
        print("-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x")
        print("\nMenu:")
        print("1. check balance")
        print("2. change pin")
        print("3. withdraw Amount")
        print("4. deposite Amount")
        print("5. Exit")
        print()
        print("-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x")



        choice = input("Insert your choice: ")

        if choice == "1":
            A.check_balance()
        elif choice == "2":
            A.change_pin()
        elif choice == "3":
            A.withdraw()
        elif choice == "4":
            A.deposit()
        elif choice == "5":
            break
        else:
            print("Invalid choice. Please enter a valid option.")
