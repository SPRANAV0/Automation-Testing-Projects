import re

logs = """
GET /balance - 200
POST /login - 401
POST /transfer - 500
GET /transactions - 200
"""

errors = re.findall(r"\b(?:4\d{2}|5\d{2})\b", logs)

print(errors)
