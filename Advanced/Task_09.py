from datetime import datetime, timedelta
import os, re

path = "D:/Python Program/23rd_Dec/Advanced/Task_09"

dates = []
for filename in os.listdir(path):
    file_path = os.path.join(path, filename)

    match = re.search(r'\d{8}', filename)
    
    if match:
        file_date = datetime.strptime(match.group(), "%Y%m%d").date()
        dates.append(file_date)

start_date = min(dates)
end_date = max(dates)
print("Start Date: ",start_date)
print("End Date: ",end_date)

delta = timedelta(days=1) 

rem_date = []

current = start_date
while current <= end_date: 
    if not current in dates: 
        rem_date.append(current) 
        current += delta
    else:   
        current += delta


print("\nMissing Reports:")
for i in rem_date:
    format_date = i.strftime("%Y%m%d")
    print(f"report_{format_date}.csv")

print("\nExpected Reports",len(dates)+len(rem_date))
print("Available Reports",len(dates))
print("Missing Reports",len(rem_date))

