import sys
import csv
from decimal import Decimal, InvalidOperation

for row in csv.reader(sys.stdin):
    if len(row) != 8:
        continue
    if row[0].strip() == "Invoice":
        continue
    try:
        invoice = row[0].strip()
        quantity = int(row[3])
        price = Decimal(row[5])
        country = row[7].strip()
        if not invoice or not country:
            continue
        if invoice.upper().startswith("C"):
            continue
        if not price.is_finite():
            continue
        if quantity <= 0 or price <= 0:
            continue
        revenue = quantity * price
        print("%s\t%s" % (country, revenue))
    except (ValueError, InvalidOperation):
        continue
