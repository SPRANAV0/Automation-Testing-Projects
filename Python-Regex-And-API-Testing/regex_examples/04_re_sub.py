import re

text = "My phone number is 9876543210"

result = re.sub(r"\d", "*", text)
print(result)
