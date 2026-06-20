import datetime

x = datetime.datetime.now()

print(x.strftime("%a"))#day
print(x.strftime("%A"))#fulday

print(x.strftime("%w"))#Weekday as a number 
print(x.strftime("%d"))#Day of month 

print(x.strftime("%b"))#month
print(x.strftime("%B"))#fullmonth
print(x.strftime("%m"))#Month as a number

print(x.strftime("%y"))#Year, short version, without century
print(x.strftime("%Y"))#Year, full version, without century

print(x.strftime("%H"))#Hour 00-23
print(x.strftime("%I"))#Hour 00-12
print(x.strftime("%M"))#Minute 00-59
print(x.strftime("%S"))#Second 00-59
print(x.strftime("%p"))#AM/PM

print(x.strftime("%j"))#Day number of year 001-366
print("date",x.strftime("%U"))#Week number of year, Sunday as the first day of week, 00-53

print(x.strftime("%c"))#Local version of date and time
print(x.strftime("%C"))#century

print(x.strftime("%x"))#Local version of date
print(x.strftime("%X"))#Local version of time

print(x.strftime("%G"))
print(x.strftime("%u"))
print(x.strftime("%V"))

