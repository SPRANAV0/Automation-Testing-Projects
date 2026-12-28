import re

text = "Rahul123 is learning Python"

print(re.findall(r"\w+", text))
