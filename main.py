from fare_calculations import calculate_fare
from flight_tools import cheapest_flight

import datetime

print(datetime.date.today())
print(calculate_fare(12))
print(cheapest_flight([
    {"code": "AA123", "to": "Sharjah", "price": 430, "seats": 10},
    {"code": "BA456", "to": "Jeddah", "price": 540, "seats": 5}]))