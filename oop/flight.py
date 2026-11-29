class Flight:
    def __init__(self, code, to, price, capacity):
        self.code = code
        self.to = to
        self.price = price
        self.capacity = capacity
        self.available_seats = capacity

    def book_seat(self):
        if self.available_seats == 0:
            raise ValueError ("No Seats Available")

        self.available_seats -= 1

    def cancel_seat(self):
        if self.capacity == self.available_seats:
            raise ValueError ("All seats are already free, nothing to cancel")

        self.available_seats += 1

    def __str__(self):
        return f"Flight {self.code} to {self.to}: has capacity of {self.capacity} with available seats {self.available_seats} and price {self.price}"



f1= Flight("AA123", "Sharjah", 430, 10)
f2 = Flight("CA789", "Dubai", 600, 12)
f3 = Flight("DA012", "Riyadh", 800, 2)

f1.book_seat()
print(f1)

f2.book_seat()
f2.book_seat()
print(f2)

f2.cancel_seat()
print(f2)

if __name__ == "__main__":
    try:
        f3.book_seat()
        f3.book_seat()
        f3.book_seat()
    except ValueError as e:
        print(e)

    else:
        print("Available Seats:", f3.seats)

    try:
        f3.cancel_seat()

    except ValueError as e:
        print(e)

    else:
        print("Available Seats:", f3.seats)
