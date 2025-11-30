from cardmask import hide

card = input("Enter 16-digit card number: ")
masked = hide(card)

print("Masked card number:", masked)