import json

initial_flights = [
    {"code": "AA123", "to": "Sharjah", "price": 430, "seats": 10},
    {"code": "BA456", "to": "Jeddah", "price": 540, "seats": 5},
    {"code": "CA789", "to": "Dubai", "price": 600, "seats": 8},
    {"code": "DA012", "to": "Riyadh", "price": 800, "seats": 3},
    {"code": "EA987", "to": "Dubai", "price": 400, "seats": 7}
]


def save_flights(data, filename = "flights"):
    with open(f"{filename}.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def load_flights(filename="flights"):
    try:
       with open(f"{filename}.json", "r", encoding="utf-8") as file:
           load_data = json.load(file)
       
    except FileNotFoundError as e:
        print(e)
        return []

    else:
        return load_data


def add_flight(new_flight, filename="flights"):
    flights = load_flights(filename)

    codes = [f["code"] for f in flights]
    if new_flight["code"] in codes:
        raise ValueError (f"Flight {new_flight['code']} already exists.")
    
    flights.append(new_flight)

    save_flights(flights, filename)


existing = load_flights("flights")

if not existing:
    save_flights(initial_flights, "flights")


new_flight = {"code": "BA432", "to": "Bahrain", "price": 890, "seats": 6}

try:
    add_flight(new_flight,"flights")
except ValueError as e:
    print(e)

new_flight = {'code':'FA555', 'to': 'Qatar', 'price': 750, 'seats': 7 }

try:
    add_flight(new_flight,"flights")
except ValueError as e:
    print(e)

print(load_flights("flights"))


with open("new_file.json", "a", encoding="utf-8") as file:
    json.dump({"paid": True, "coupon": None}, file)