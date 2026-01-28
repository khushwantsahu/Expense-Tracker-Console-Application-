from datetime import datetime
import csv
import os

file_name = "Expence_Tracker.csv"
class Expence_file:
    def __init__(self):
        line = ["sno","Catagory","Amount","Date"]
        if not os.path.exists(file_name):
                with open(file_name,"w")as file:
                    writer = csv.writer(file)
                    writer.writerow(line)
    

    def get_sno(self):
        last_row_sno = None
        try:
            with open(file_name,"r")as file:
                '''for line in file:
                    if line.strip():
                        last_line = line
            if last_line:
                return int(last_line.split(",")[0])
            else:
                return 0'''

                reader = csv.reader(file)
                next(reader)
                for row in reader:
                    if len(row) != 4:
                        continue
                    last_row_sno = row[0]
                if last_row_sno:
                    return int(last_row_sno)
        except ValueError as err:
            print(err)
        except Exception as er:
            print(er)
        return 0

    def add_in_file(self,obj,sno):
        line = [sno,obj.catagory,obj.amount,obj.date]
        try:
            with open(file_name,"a")as file:
                writer = csv.writer(file)
                writer.writerow(line)
                print(f"\n{sno} , {obj.catagory} , {obj.amount} , {obj.date}")
        except FileNotFoundError as err:
            print(err)
        
class Spending_Summery:
    
    def monthly_summery(self,month,year):
        totals = { "FOOD":0,"TRAVEL":0,"SHOPPING":0,"BILL":0,"OTHER":0 }
        total_spending_in_month = 0
        try:
            with open(file_name,"r")as file:
                reader = csv.reader(file)
                next(reader)
                for read in reader:
                    if len(read) != 4:
                        continue
                    catagory,amount,date_str, = read[1],read[2],read[3]
                    date_obj = datetime.strptime(date_str,"%d-%m-%Y")
                    if date_obj.month == month and date_obj.year == year:
                        total_spending_in_month += int(amount)
                        if date_obj.month == month and date_obj.year == year:
                            totals[catagory if catagory in totals else "OTHER"] += int(amount)
        except ValueError as err:
           print(err)
        except FileNotFoundError as error:
            print(error)
        except Exception as er:
           print(er)
        
        return (total_spending_in_month,totals)
    

    def all_expences(self):
        try:
            with open(file_name,"r")as file:
                reader = csv.reader(file)
                next(reader)
                for read in reader:
                    if len(read) == 4:
                        print(f"No. : {read[0]} , Catagory : {read[1]} , Amount : {read[2]} , Date : {read[3]}")
        except FileNotFoundError as error:
            print(error)
        except Exception as error:
            print(error)

