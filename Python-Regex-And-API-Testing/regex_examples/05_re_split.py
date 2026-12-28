import re

text = "Java,Python;C++ SQL"

result = re.split(r"[,; ]+", text)
print(result)
