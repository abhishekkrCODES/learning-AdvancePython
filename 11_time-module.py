import time

name = input("Enter your name: ")
hour = time.localtime().tm_hour

if 5 <= hour < 12:
    greeting = "Good Morning"
elif 12 <= hour < 17:
    greeting = "Good Afternoon"
elif 17 <= hour < 21:
    greeting = "Good Evening"
else:
    greeting = "Good Night"

print(f"{greeting}, {name}!")
print("Current time:", time.strftime("%I:%M %p"))