from datetime import date
import os
import re

def create_folder():
    today_date = date.today()

    pattern = r"^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])"

    if re.match(pattern,str(today_date)): 
        make_folder = os.makedirs(f"D:/Python Program/23rd_Dec/Basic/{today_date}",exist_ok=True)
        print("Folder created successfully: ",today_date)
        # print("Valid Date")
    else:
        print("Not Valid Date So Folder is not create")


create_folder()