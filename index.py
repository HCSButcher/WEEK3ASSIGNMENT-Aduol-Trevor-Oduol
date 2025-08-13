# Calculate discount function
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount = (discount_percent / 100) * price
        return price - discount
    else:
        return price

try:
    price = float(input('Enter the original price: '))    
    discount_percent = float(input('Enter the discount percentage: '))
    
    final_price = calculate_discount(price, discount_percent)
    
    if discount_percent >= 20:
        print(f'The final price after discount is: {final_price}')
    else:
        print(f'You are not eligible for a discount. Final price: {final_price}')

except ValueError:
    print("Please enter valid numeric values for price and discount.")
