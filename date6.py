import datetime

hour = int(input("Enter hour (0-12): "))
minute = int(input("Enter minute: "))
second = int(input("Enter second: "))

x = datetime.datetime(2026, 1, 1, hour, minute, second)

print("Formatted Time:", x.strftime("%I:%M:%S:%p"))
