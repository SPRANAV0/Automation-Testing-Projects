import re

password = "Rahul@123"

pattern = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$"

if re.fullmatch(pattern, password):
    print("Strong password")
else:
    print("Weak password")
