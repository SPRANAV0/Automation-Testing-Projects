import re

text = "Date: 24-12-2026"

pattern = r"(\d{2})-(\d{2})-(\d{4})"

result = re.search(pattern, text)

if result:
    print("Day:", result.group(1))
    print("Month:", result.group(2))
    print("Year:", result.group(3))
    print("Full match:", result.group(0))
