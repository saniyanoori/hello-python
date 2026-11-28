item_name = 'laptop'
price = 1200
quantity = int(input("Enter the quantity of laptops you want to buy: "))
discount = 0.2

total_price = price * quantity
discount_amount = total_price * discount

final_price = total_price - discount_amount

print(f'The total price for {quantity} {item_name}(s) is: ${total_price:.2f}')
print(f'The discount amount is: ${discount_amount:.2f}')
print(f'The final price is: ${final_price:.2f}')

print(f'The Types are:\nitem_name is {type(item_name)}\nprice is {type(price)}\nquantity is {type(quantity)}\ndiscount is {type(discount)}\ntotal_price is {type(total_price)}\ndiscount_amount is {type(discount_amount)}\nfinal_price is {type(final_price)}')