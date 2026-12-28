import re

email = "rahul@gmail.com"

pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

if re.fullmatch(pattern, email):
    print("Valid email")
else:
    print("Invalid email")

# This is a practical basic validation pattern, not a complete
# implementation of every valid email address format.
