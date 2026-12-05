# simple cashier sim + prints input data from user 
cname = input("Name?")

items = input("How many items purchased?")
items = int(items)

price = input("Price of each item? (2 dp.)")
price = float(price)

tprice = price*items

payment = input("How much are you paying with? (2 dp.)")
payment = float(payment)

change = payment-tprice 
print("Your change is £",change)

print("RECRIPT DATA")
print("ITEMS QTY:",items)
print("PRICE PER:",price) 
print("TOTAL:",tprice)
print("CHANGE:",change)
print("NAME:",cname)
