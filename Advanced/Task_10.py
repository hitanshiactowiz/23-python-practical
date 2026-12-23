from datetime import datetime, timedelta
import os, re

path = "D:/Python Program/23rd_Dec/Advanced/Task_10"

for filename in os.listdir(path):
    file_path = os.path.join(path, filename)
    print(filename)