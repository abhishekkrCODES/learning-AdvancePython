#program for greeting according to the local time.

# Import the built-in time module
# It provides functions to get the current date and time.
import time

# Take the user's name as input
name = input("Enter your name: ")

# Get the current local hour from the system
# tm_hour returns the hour in 24-hour format (0 to 23).
hour = time.localtime().tm_hour

# Check whether the current hour is between 5 AM and 12 PM
if 5 <= hour < 12:
    greeting = "Good Morning"

# Check whether the current hour is between 12 PM and 5 PM
elif 12 <= hour < 17:
    greeting = "Good Afternoon"

# Check whether the current hour is between 5 PM and 9 PM
elif 17 <= hour < 21:
    greeting = "Good Evening"

# If none of the above conditions are true, greet Good Night
else:
    greeting = "Good Night"

# Display the greeting along with the user's name
# f-string allows us to insert variables inside a string.
print(f"{greeting}, {name}!")

# Display the current time in 12-hour format (AM/PM)
# %I = Hour, %M = Minutes, %p = AM or PM
print("Current time:", time.strftime("%I:%M %p"))
print("Current time:", time.strftime("%H:%M:%S %p"))
