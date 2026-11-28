def calculate_fare(age):

    if  age < 0:
        raise ValueError ("Age cannot be negative.")
    
    
    if age < 5:
        return 0

    elif age < 18:
        return 200

    elif age == 50:
        return 400*0.90

    elif age >= 60:
        return 280


    else:
        return 400

def read_age():
    while True:
        text = input("Enter your age, or q to quit:")
        if text.lower() == 'q':
            return None
        try: 
            age = int(text)

        except ValueError:
            print("Please type a number")
        else:    
            return age

if __name__ == "__main__":
    while True:
        age = read_age()
        if age is None:
            break
        else:
            try:
                fare = calculate_fare(age)

            except ValueError as e:
                print(e)

            else:
                print("Your fare is:", fare)