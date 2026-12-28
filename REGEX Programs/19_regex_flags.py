import re

text = "PYTHON is Easy"

result = re.search("python", text, re.I)

if result:
    print(result.group())
