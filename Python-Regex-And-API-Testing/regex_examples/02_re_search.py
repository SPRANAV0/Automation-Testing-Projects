import re

text = "Python is easy"

result = re.search("easy", text)

if result:
    print("Pattern found")
else:
    print("Not found")
