from datetime import datetime
import calendar

now_time = datetime.now()
print("Current GMT time:", now_time)

year_output = calendar.calendar(2021)
print("\n" + year_output)
