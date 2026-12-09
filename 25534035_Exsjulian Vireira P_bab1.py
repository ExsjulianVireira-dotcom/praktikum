#Menghitung subtotal
cart_prices = [12000, 15000, 10000, 13000]
subtotal = 0

for price in cart_prices:
    subtotal = subtotal + price

print("Subtotal:", subtotal)


#Menghitung rata-rata
if len(cart_prices) > 0:
    average_price = subtotal / len(cart_prices)
    print("Rata-rata harga barang:", average_price)
else:
    print("Keranjang masih koskdasjfhjsafong.")