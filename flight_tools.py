def cheapest_flight(flights):
    if not flights:
        return None

    else:
        cheapest = flights[0]

        for flight in flights:
            if flight["price"] < cheapest["price"]:
                cheapest = flight


    return cheapest


def total_seats(flights):
    return sum(flight["seats"] for flight in flights)