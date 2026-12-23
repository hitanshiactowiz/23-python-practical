
import os
import re
from datetime import datetime, date

path = "D:/Python Program/23rd_Dec/Advanced/Task_10"


for root, dirs, files in os.walk(path):
    for name in files:
        print(name)

