from datetime import date
import os , re

path = "D:/Python Program/23rd_Dec/Basic/Task_02"

pattern = r"\d+"
number = []
for filename in os.listdir(path):
    file_path = os.path.join(path, filename)
    match_number = re.findall(pattern,filename)
    number.extend(map(int,match_number))

for num in number:
    print("Product ID: ",num)

today_date = date.today()
print("Extraction Date:",today_date)
print("Total Valid Product:",len(number))