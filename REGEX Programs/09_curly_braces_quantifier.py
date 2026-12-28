import re

text = "123 1234 12345"

print(re.findall(r"\d{4}", text))
# Note: this can match four digits inside a longer number.
