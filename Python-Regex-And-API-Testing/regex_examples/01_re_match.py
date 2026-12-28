import re

text = "Python is easy"

result = re.match("Python", text)
print(result)

result = re.match("easy", text)
print(result)  
