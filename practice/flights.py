flights = [
    {"code": "AA123", "to": "Sharjah", "price": 430, "seats": 10},
    {"code": "BA456", "to": "Jeddah", "price": 540, "seats": 5},
    {"code": "CA789", "to": "Dubai", "price": 600, "seats": 8},
    {"code": "DA012", "to": "Riyadh", "price": 800, "seats": 3},
    {"code": "EA987", "to": "Dubai", "price": 400, "seats": 7}
]

for flight in flights:
    if flight["price"] < 500:
        print(f"Flight {flight['code']} to {flight['to']} is available for AED {flight['price']}.")


total_seats = sum(flight["seats"] for flight in flights)
print(f"Total available seats across all flights: {total_seats}")

unique_destination = set()
for flight in flights:
    unique_destination.add(flight['to'])

print(unique_destination)


cheap_flight = min(flight["price"] for flight in flights)

for flight in flights:
    if flight['price'] == cheap_flight:
        print('The Cheapest Flight is:', flight['code'])



flights.append({
    "code": "BA432", "to": "Bahrain", "price": 890, "seats": 6
})


print(f'Total Available Flights are: {len(flights)}')

# manual loop version

if not flights:
    print("No flights available")

else:
    cheapest = flights[0]

    for flight in flights:
        if flight["price"] <= cheapest["price"]:
            cheapest = flight


    print("Cheapest Flight is:", cheapest["code"])


# Comprehension
print("Comprehension:")

# this code check for flight code and store in list
list_of_flight_codes = [f["code"] for f in flights]
print(list_of_flight_codes)

# this code check for flight which has price less than 500
under_500_flights = [f for f in flights if f["price"] < 500]
print(under_500_flights)

# this code create a dict of code: price 
flight_dict = {f["code"]: f["price"] for f in flights}
print(flight_dict)

# this code return set of destination
destinations = {f["to"] for f in flights}
print(destinations)

# this code calculate discount price and subtracted from original price and return a list of final price
final_price = [(f["price"] - f["price"] * (10/100)) for f in flights]
print(final_price)

morethan5seats = [f["code"] for f in flights if f["seats"] > 5]
print(morethan5seats)