from datetime import datetime
import csv
import os
import sys
import Expence_class as ES

class Expense:
    def __init__(self,catagory ,amount,date):
        self.date = date
        self.amount = amount
        self.catagory = catagory

    @property
    def date(self):
        return self._date
    
    @date.setter
    def date(self,date):
        try:
            unformated_date = datetime.strptime(date,"%d-%m-%Y").date()
            formated_date = datetime.strftime(unformated_date,"%d-%m-%Y")
        except Exception :
            print("date is not Formated / Invalid Date / Empty date")
        self._date = formated_date
    
    @property
    def amount(self):
        return self._amount
    
    @amount.setter
    def amount(self,amount): 
        if not amount:
            raise ValueError("Invalid Value")
        self._amount = amount
    
    @property
    def catagory(self):
        return self._catagory
    
    @catagory.setter
    def catagory(self,catagory):
        catag = ["FOOD","TRAVEL","SHOPPING","BILL","OTHER"]
        if catagory not in catag:
            raise ValueError("Write Catagoory Correctly")
        self._catagory = catagory
        

    def call_class(self):
        expence_tracker = ES.Expence_file()
        sno = expence_tracker.get_sno()
        expence_tracker.add_in_file(obj = self,sno=sno+1)

    @classmethod
    def add_expences(cls):
        catagory = input("\nCatagory(FOOD,TRAVEL,SHOPPING,BILL,OTHER) \n: ").upper()
        amount = int(input("Amount(RUPEE) : "))
        date = input("Date(DD-MM-YYY) : ")
        return cls(catagory,amount,date)


def main():
        while(True):
            print("\nSelect :- \n1.\tAdd Expences \n2.\tMonthly Summery \n3.\tViwe all Expences   \n4.\tExit")
            s_no = int(input("\nSelect Serial Number : "))
            spending_summery = ES.Spending_Summery()

            if s_no == 1:
                expences = Expense.add_expences()
                expences.call_class()
                print(f"------------Added-------------")

            elif s_no == 2:
                month_name = ["Jan","Feb","Mar","Apl","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
                print("\nSummery : ")
                Month = int(input("Enter Month Number: "))
                Year  = int(input("Enter Year : "))
                total_spend_in_month , Each_spent = spending_summery.monthly_summery(month = Month,year = Year)
                print(f"\nmonthly Summery :{month_name[Month+1]} {Year}\nTotal Spending : {total_spend_in_month}")
                for key in Each_spent:
                    if Each_spent[key] > 0:
                        print(f"{key}  :  {Each_spent[key]}")
                print("------------All Expences Done-------------")

            elif s_no == 3:
                print("\nAll Expences : ")
                spending_summery.all_expences()
                print(f"\n------------All Expences Done-------------\n")

            elif s_no == 4:
                sys.exit()
            else:
                print("------Type the correct serial number-----")
        

if __name__ == "__main__":
    main()
    