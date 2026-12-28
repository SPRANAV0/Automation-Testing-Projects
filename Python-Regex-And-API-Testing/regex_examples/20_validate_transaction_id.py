import re

transaction_id = "TXN20261224001"

pattern = r"^TXN\d{11}$"

if re.fullmatch(pattern, transaction_id):
    print("Transaction ID format is valid")
else:
    print("Invalid transaction ID")
