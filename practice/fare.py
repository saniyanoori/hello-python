while True:
    text = input("Enter your age, or q to quit:")
    if text.lower() == 'q':
        break
    try: 
        age = int(text)
    except ValueError:
        print("Please type a number")
    else:     
        if age < 0:
            print("Age cannot be negative. Please enter a valid age.")
            continue
    
        if age < 5:
            fare = 0

        elif age < 18:
            fare = 200

        elif age >= 60:
            fare = 280

        else:
            fare = 400

        print(f'The fare amount is AED {fare:.2f}')