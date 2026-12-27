import sys
from decimal import Decimal

current_country = None
total_revenue = Decimal("0")
for line in sys.stdin:
    country, revenue = line.strip().split("\t", 1)
    revenue = Decimal(revenue)
    if current_country == country:
        total_revenue += revenue
    else:
        if current_country is not None:
            print("%s\t%s" % (current_country, total_revenue))
        current_country = country
        total_revenue = revenue
if current_country is not None:
    print("%s\t%s" % (current_country, total_revenue))
