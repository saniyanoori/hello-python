flights = []

if not flights:
    print("No flights available")

else:
    cheapest = flights[0]

    for flight in flights:
        if flight["price"] <= cheapest["price"]:
            cheapest = flight


    print("Cheapest Flight is:", cheapest["code"])

cheapest = flights[0]

for flight in flights:
    if flight["price"] <= cheapest["price"]:
        cheapest = flight


print("Cheapest Flight is:", cheapest["code"])