order_list = ['Pizza', 'Burger', 'Pasta', 'Salad', 'Sushi']

order_list.append('Tacos')
order_list.remove('Salad')

sorted_orders = sorted(order_list)
print("Sorted Orders:", sorted_orders, "Total Orders:", len(sorted_orders))

sentence = input("Enter a sentence: ")
print(len(sentence.split()))
print(sentence.upper())
print(sentence[::-1])


word = input("Enter a word: ")
clean_word = word.lower().replace(" ", "")

if clean_word == clean_word[::-1]:
    print(f"{word} is a palindrome.")

else:
    print(f"{word} is not a palindrome.")


a = ['x', 'y']
b = a

b.append('z')
print(a)