from Logistics_Function import *

menu = """
-------------------------------------------------
|collection Rate|   Amount Per Parcel	|Basepay|
|---------------|-----------------------|-------|
|less than 50 %	|		     160|5,000	|
|50 - 59 %	|		     200|5,000	|
|60 - 69 %	|		     250|5,000	|
|>= 70 %	|		     500|5,000	|
-------------------------------------------------

"""

print(menu)

deliveries = int(input("Enter collection Rate: "))
print(calculate_rider_wage(deliveries))