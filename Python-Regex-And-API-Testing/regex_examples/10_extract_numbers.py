import re

text = "Rahul has 25 books and 10 pens"

print(re.findall(r"\d+", text))
