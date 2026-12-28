import re

text = "cat category catfish"

print(re.findall(r"\bcat\b", text))
