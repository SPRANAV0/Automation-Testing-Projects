import re

text = "<name>Rahul</name><name>Mahesh</name>"

print(re.findall(r"<name>.*</name>", text))
print(re.findall(r"<name>.*?</name>", text))

# For real JSON or HTML processing, use a proper parser instead of regex.
