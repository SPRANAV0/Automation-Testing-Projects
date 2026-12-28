import re

text = "I have 10 pens and 20 books"

result = re.findall(r"\d+", text)
print(result)
