import qrcode
import time
import random
from datetime import datetime
import mysql.connector
import matplotlib.pyplot as plt

class BOB(BaseException):
    def __init__(self,userid ="",balance=""):
        self.balance = balance
        self.userid = userid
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
        print("Welcome to Net Banking Website...")

    def Generate_QR_CODE(self):
        upi_id = str(input("insert your upi id to Generate a QR code"))
        file = str(input("insert File name to save QR code(png formate file)"))
        upi_url = f"upi://pay?pa={upi_id}&pn=YourName&mc=0000&tid=1234567890&tr=123456789012345&tn=PaymentForProduct&am=100.00&cu=INR&url=https://www.yourwebsite.com"
        qr = qrcode.QRCode(version=1,error_correction=qrcode.constants.ERROR_CORRECT_L,box_size=10,border=4)
        qr.add_data(upi_url)
        qr.make(fit=True)
        img = qr.make_image(fill="black", back_color="white")
        img.save(file)
        img.show()

    def Transaction_History(self):
        userid = str(input("insert account user id to fetch pass book"))
        print("*")
        print("press 1 for print passbook")
        print("press 2 for Generate text File")
        print("*")
        ans = int(input("insert your valid choice for passbook"))
        if ans == 1:
            query = f"SELECT * FROM `{userid}`"
            self.cursor.execute(query)
            data = self.cursor.fetchall()
            print("*")
            print("x-x-x-x-x-x-x-x-x-pass-book-x-x-x-x-x-")
            print()
            for i in data:
                print(f"No. : {i[0]} , Date : {i[1]} , Time : {i[2]} , Account_Number : {i[3]} , Current_Amount : {i[4]} , Update_Amount : {i[5]}")
            print()
            print("x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x")
            print("*")
        else:
            file_name = str(input("insert file name this formate(.txt) "))
            f = open(file_name,'w')
            query = f"SELECT * FROM `{userid}`"
            self.cursor.execute(query)
            data = self.cursor.fetchall()
            print("*")
            print(f"Generate passbook soft copy in {file_name}")
            time.sleep(3)
            print()
            for i in data:
                f.write(f"No. : {i[0]} , Date : {i[1]} , Time : {i[2]} , Account_Number : {i[3]} , Current_Amount : {i[4]} , Update_Amount : {i[5]}")
                f.write("\n")
            print("Sucessfully Generated")
            print()
            print("x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x")
            print("*")

    def graph(self):
        starting_date = input("Insert first date to create graph (YYYY-MM-DD): ").strip()
        ending_date = input("Insert ending date to create graph (YYYY-MM-DD): ").strip()
        userid = input("Insert user ID: ").strip()

        # SQL Query to fetch transactions within the given date range
        query = f"SELECT update_Amount FROM `{userid}` WHERE Date BETWEEN '{starting_date}' AND '{ending_date}' ORDER BY Date"

        try:
            self.cursor.execute(query)
            data = self.cursor.fetchall()

            if not data:
                print("No transactions found in the given date range.")
            else:
                withdraw = 0
                deposit = 0

                # Fetch data
                for i in data:
                    amount = int(i[0])
                    if amount > 0:
                        deposit += amount
                    else:
                        withdraw += abs(amount)

                # Labels and values
                categories = ["Withdraw", "Deposit"]
                amounts = [withdraw, deposit]
                colors = ["red", "green"]  # Withdraw -> Red, Deposit -> Green
                bar_width = 0.3  # Bar width
            
                # Create bar chart
                plt.figure(figsize=(6, 4))
                plt.bar(categories, amounts, color=colors, width=bar_width)

                # Labels and Title
                plt.xlabel("Transaction Type")
                plt.ylabel("Amount")
                plt.title("Withdraw vs Deposit Comparison")
                
                # Add value labels on bars
                for i, v in enumerate(amounts):
                    plt.text(i, v + 5, str(v), ha="center", fontsize=12, fontweight="bold")

                # Adjust spacing between bars
                plt.subplots_adjust(left=0.2, right=0.8, top=0.9, bottom=0.2)

                # Show the graph
                plt.show()

        except mysql.connector.Error as e:
            print(f"Database error: {e}")

    def withdraw(self,Transaction_id,amount):
        # add Details
        Account_number = str(input("Insert your account Number: "))
        query = "SELECT balance, userid FROM account_details WHERE account_number = %s"
        # fetch value
        try:
            self.cursor.execute(query, (Account_number,))
            result = self.cursor.fetchone()
            if result is None:
                print("Error: Account not found")
                return
            balance, userid = result
        except mysql.connector.Error as e:
            print(f"Something Error 1: {e}")
            return
        # start process
        print(f"Your current balance is: {balance}")
        print("Processing withdrawal...")
        time.sleep(2)
        try:
            if balance < amount:
                raise Exception("Insufficient Money in your account!")
            balance -= amount
            print("Successfulkly done")
            # update data in account_details
            update_query = "UPDATE account_details SET balance = %s WHERE account_number = %s"
            self.cursor.execute(update_query, (balance, Account_number))
            self.connection.commit()
            print("Balance updated successfully.")
            # update data in passbook
            time.sleep(2)
            current_datetime = datetime.now()
            current_date = current_datetime.date()
            current_time = current_datetime.strftime('%H:%M:%S')
            query = f"INSERT INTO `{userid}` (Date, Time, C_A_Number, Current_Amount, update_Amount) VALUES (%s, %s, %s, %s, %s);"
            self.cursor.execute(query, (current_date, current_time, Transaction_id, balance, -amount))
            self.connection.commit()
            print("Successfully recorded transaction in your passbook.")
        except Exception as e:
            print(f"Something Error 2: {e}")

    def MobileRecharge(self):
        Number = str(input("insert your Mobile Number"))
        print(f"Mobile Number {Number} Clarification sent. Re-enter OTP:")
        time.sleep(2)
        x = random.randint(1000, 9999)
        print(f"OTP is: {x}")

        while True:
            otp = int(input("Insert OTP: "))
            if otp == x:
                print("Valid OTP")
                while True:
                    print("*")
                    print("Press 1 for this RECHARGE --> Recharge Amount: ₹199, Plan: 28 Days, 1.5GB/day, Unlimited Calls, Transaction ID: TXN123456789")
                    print("Press 2 for this RECHARGE --> Recharge Amount: ₹299, Plan: 56 Days, 2GB/day, Unlimited Calls, Transaction ID: TXN987654321")
                    print("Press 3 for this RECHARGE --> Recharge Amount: ₹399, Plan: 84 Days, 3GB/day, Unlimited Calls, Transaction ID: TXN456123789")
                    print("Press 4 for exit menu")
                    print("*")
                    
                    n = str(input("Insert your choice: "))
                    
                    if n == "1":
                        Transaction_ID = "TXN123456789"
                        amount = 199
                        self.withdraw(Transaction_ID, amount)
                        print("Recharge Successfully on your Mobile Number")
                        break
                    elif n == "2":
                        Transaction_ID = "TXN987654321"
                        amount = 299
                        self.withdraw(Transaction_ID, amount)
                        print("Recharge Successfully on your Mobile Number")
                        break
                    elif n == "3":
                        Transaction_ID = "TXN456123789"
                        amount = 399
                        self.withdraw(Transaction_ID, amount)
                        print("Recharge Successfully on your Mobile Number")
                        break
                    elif n == "4":
                        break
                    else:
                        print("Insert valid choice")
                break
            else:
                print("Wrong OTP inserted, please try again")

    # def pay_bill(self):
    #     print("press 1 for pay water bill")
    #     print("press 2 for pay gas bill")
    #     print("press 3 for exit menu")
    #     n = int(input("insert your valid choice"))
    #     while True:
    #         if n == 1:
    #             Transaction_id = "RTX1346OPG12"
    #             water_bills = {
    #                     "123456": ["Rohit Sharma", 500, "2025-02-20", "Unpaid"],
    #                     "654321": ["Amit Verma", 750, "2025-02-18", "Unpaid"],
    #                     "987654": ["Priya Singh", 1200, "2025-02-25", "Unpaid"]
    #                           }
    #             id = str(input("insrty your id"))
    #             for i in water_bills:
    #                 if id == i:
    #                     name,amount,date,status = water_bills[i]
    #                     if water_bills[id][3] == "Unpaid":
    #                         print("--------Your water bill Details---------")
    #                         print(f"Consumer Name : {name}")
    #                         print(f"Bill Amount   : ₹{amount}")
    #                         print(f"Due Date      : {date}")
    #                         print(f"Payment Status: {status}")
    #                         print("----------------------------------------")
    #                         print()
    #                         self.withdraw(Transaction_id,amount)
    #                         print(f"₹{amount}. Processing payment...")
    #                         time.sleep(2)
    #                         print("\n✅ Payment Successful! Thank you for paying your bill.\n")
    #                         water_bills[id][3] = "Paid"
    #                         break
    #                     else:
    #                         print("Your water bill is allready pay.. Thank you")
    #                     break
    #                 else:
    #                     print("your id is not recorded")

    #         elif n == 2:
    #             Transaction_id = "ROX5782OPG12"

    #             gas_bills = {
    #                         "111222": ["Rajesh Kumar", 120, 170, "2025-02-22", "Unpaid"],
    #                         "333444": ["Neha Gupta", 300, 360, "2025-02-19", "Unpaid"],
    #                         "555666": ["Amit Sharma", 80, 130, "2025-02-25", "Unpaid"]
    #                         }
                
    #             # calculate bill
    #             GAS_RATE = 10
    #             id = str(input("insrty your id"))
    #             for i in water_bills:
    #                 if id == i:
    #                     if gas_bills[id][4] == "Unpaid":
    #                         name,current_reading,previous_reading,date,status = water_bills[i]
    #                         units_consumed = current_reading - previous_reading
    #                         bill_amount = units_consumed * GAS_RATE
    #                         print("---------------- Gas Bill Details ------------------")
    #                         print(f"Consumer Name   : {name}")
    #                         print(f"Previous Reading: {previous_reading} units")
    #                         print(f"Current Reading : {current_reading} units")
    #                         print(f"Units Consumed  : {units_consumed} units")
    #                         print(f"Bill Amount     : ₹{bill_amount}")
    #                         print(f"Due Date        : {date}")
    #                         print(f"Payment Status  : {status}\n")
    #                         print("---------------------------------------------------")
    #                         self.withdraw(Transaction_id,amount)
    #                         print(f"₹{amount}. Processing payment...")
    #                         time.sleep(2)
    #                         print("\n✅ Payment Successful! Thank you for paying your bill.\n")
    #                         gas_bills[id][4] = "Paid"
    #                     else:
    #                         print("Your water bill is allready pay.. Thank you")
    #                     break
    #                 else:
    #                     print("id is not record")
    #         elif n == 3:
    #             break
    #         else:
    #             print("Insert valid chocie")

    # def tickit_booking(self):
        # train_dict = {}
        # bus_dict = {}
        # flight_dict = {}
        # print("press 1 for bus booking")
        # print("press 2 for train booking")
        # print("press 3 for flight booking")
        # print("press 4 for exit menu")
        # n = int(input("insert your choice"))
        # while True:
        #     if n == 1:
        #         name = str(input("insert your Name"))
        #         mobile = str(input("insert your Mobile Numebr"))
        #         sit = int(input("insert No. of Booking Sit"))
        #         First = str(input("insert Starting place"))
        #         end = str(input("insert Ending Place"))
        #         date = str(input("insert traveling sit (yyyy-mm-dd) Foramte"))
        #         prize = random.randint(299,399)
        #         prize = prize * sit
        #         userid = name + str(prize)
        #         transaction = random.randint(999999999999,1000000000000)
        #         print(f"pay {prize} for booking")
        #         # pay kerva mate otp system rakhi sakay se
        #         print("pay...")
        #         self.withdraw(transaction,prize)
        #         time.sleep(3)
        #         print("Pay Sucessfully")
        #         print()
        #         print("============================================================")
        #         print(f"Person name : {name}")
        #         print(f"userid is : {userid}")
        #         print(f"traveling {First} to {end} ")
        #         print(f"booking No. of sit is : {sit}")
        #         print(f"pay money is : {prize}")
        #         print(f"Transaction id : {transaction}")
        #         print(f"Traveling Date id : {date}")
        #         print("============================================================")
        #         print()
        #         bus_dict[userid] = [name,First,end,prize,sit,transaction,date]

        #     elif n == 2:
        #         name = str(input("insert your Name"))
        #         mobile = str(input("insert your Mobile Numebr"))
        #         sit = int(input("insert No. of Booking Sit"))
        #         First = str(input("insert Starting place"))
        #         end = str(input("insert Ending Place"))
        #         date = str(input("insert traveling sit (yyyy-mm-dd) Foramte"))
        #         prize = random.randint(799,899)
        #         prize = prize * sit
        #         userid = name + str(prize)
        #         transaction = random.randint(999999999999,1000000000000)
        #         print(f"pay {prize} for booking")
        #         # pay kerva mate otp system rakhi sakay
        #         print("pay...")
        #         self.withdraw(transaction,prize)
        #         time.sleep(3)
        #         print("Pay Sucessfully")
        #         print()
        #         print("============================================================")
        #         print(f"Person name : {name}")
        #         print(f"userid is : {userid}")
        #         print(f"traveling {First} to {end} ")
        #         print(f"booking No. of sit is : {sit}")
        #         print(f"pay money is : {prize}")
        #         print(f"Transaction id : {transaction}")
        #         print(f"Traveling Date id : {date}")
        #         print("============================================================")
        #         print()
        #         train_dict[userid] = [name,First,end,prize,sit,transaction,date]

        #     elif n == 3:
        #         name = str(input("insert your Name"))
        #         mobile = str(input("insert your Mobile Numebr"))
        #         sit = int(input("insert No. of Booking Sit"))
        #         First = str(input("insert Starting place"))
        #         end = str(input("insert Ending Place"))
        #         date = str(input("insert traveling sit (yyyy-mm-dd) Foramte"))
        #         prize = random.randint(2999,3999)
        #         prize = prize * sit
        #         userid = name + str(prize)
        #         transaction = random.randint(999999999999,1000000000000)
        #         print(f"pay {prize} for booking")
        #         # pay kerva mate otp system rakhi sakay se
        #         print("pay...")
        #         self.withdraw(transaction,prize)
        #         time.sleep(3)
        #         print("Pay Sucessfully")
        #         print()
        #         print("============================================================")
        #         print(f"Person name : {name}")
        #         print(f"userid is : {userid}")
        #         print(f"Mobile no. is : {mobile}")
        #         print(f"traveling {First} to {end} ")
        #         print(f"booking No. of sit is : {sit}")
        #         print(f"pay money is : {prize}")
        #         print(f"Transaction id : {transaction}")
        #         print(f"Traveling Date id : {date}")
        #         print("============================================================")
        #         print()
        #         flight_dict[userid] = [name,First,end,prize,sit,transaction,date]

        #     elif n == 4:
        #         break
        #     else:
        #         print("isnert vslid chocie")
def main():
    B = BOB() 
    while True:
        print("press 1 for Generate a QR Code")
        print("press 2 for Generate a graph")
        print("press 3 for Generate a text file for passbook")
        print("press 4 for service")
        print("press 5 for exit menu")
        n = int(input("insert valid choice"))
        if n == 1:
            B.Generate_QR_CODE()
        elif n == 2:
            B.graph()
        elif n == 3:
            B.Transaction_History()
        elif n == 4:
            print("-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-")
            print()
            print("press 1 for Mobile recharge")
            # print("Press 2 for pay bill")
            # print("press 3 for tickit booking for Flight tickit,bus tickit,")
            print("press 2 for break")
            print()
            print("-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-x-")
            n = int(input("insert your valid choice"))
            if n == 1:
                B.MobileRecharge()
            # elif n == 2:
            #     B.pay_bill()
            # elif n == 3:
            #     B.tickit_booking()
            else:
                print("Thank you! have a nice day")
        elif n == 5:
            break
        else:
            print("insert valid choice")