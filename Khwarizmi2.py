list_of_prices = [2, 3, 22, 42, 8, 11]
total_price = 0
for price in list_of_prices:
    print(price)
    total_price += price

print(f"The total price is {total_price}")
print(f"The avarage price is {total_price / len(list_of_prices)}")
print(f"The amount of prices above 10 is {len([price for price in list_of_prices if price > 10])}")
