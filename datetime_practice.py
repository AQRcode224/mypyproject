import datetime 
# test = dir(datetime)
# print(test)


# today = datetime.date.today()

# print(today)



# current_time = datetime.datetime.now()

# print(current_time)



# today = datetime.datetime.now()

# print(today.year)
# print(today.month)
# print(today.day)
# print(today.hour)
# print(today.minute)
# print(today.second)

# today=datetime.datetime.now()
# print(today.weekday())

# print(today.strftime("%A %d %B %Y at %I:%M %p"))

#Convert a date into a different format
# date_text = "04-11-2026"
# convert_date = datetime.datetime.strptime(date_text,"%d-%m-%Y")
# print(convert_date.month)
# print(convert_date.year)
# date1 = datetime.date(2026, 11, 4)
# date2 = datetime.date(2026, 11, 10)
# convert_date = date2-date1
# print(convert_date.days)

# start_date = datetime.date(2026, 11, 4)
# end_date = datetime.date(2026, 11, 25)
# date_diff = end_date - start_date
# print(date_diff.days)

#Add days to a date
# booking_date = datetime.date(2026, 11, 4)
# time_n = datetime.timedelta(days=7)
# new_date= booking_date +time_n
# print(new_date)

 
#Subtract days from a date
# difference = datetime.timedelta(days=10)
# feature_date = datetime.date(2026,11,25)
# past_date = feature_date - difference 
# print(past_date)

# time = datetime.timedelta(hours=3, minutes=30)
# print(time)

#Add hours and minutes to a datetime
# date = datetime.datetime(2026, 11, 4, 8, 0) 
# duration = datetime.timedelta(hours=3,minutes=30)
# new_time = date + duration
# print(new_time)


#Calculate a person's age
# dob = datetime.date(2000, 3, 15)
# today_date = datetime.date.today()
# result =  today_date - dob
# print(result.days) 

#Find the future date 
tdate = datetime.date.today()
days = datetime.timedelta(days=14)
deadline =tdate +days
print(deadline.strftime("Your assignment deadline is:%a %d %B %Y"))



