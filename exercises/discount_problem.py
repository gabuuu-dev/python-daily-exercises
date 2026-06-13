# Instructions:
# Create a function that takes two arguments: the original price and the discount 
# percentage as integers and returns the final price after the discount.
# Your answer should be rounded to two decimal places.

def discountCalc(originalPrice: float, discountInt: int) -> float:
    # convert the discount percentage to an amount of money
    discountInt = originalPrice * (discountInt / 100)
    # subtract the discount amount from the original price
    totalPrice = originalPrice - discountInt
    # round the final price to two decimal places and return it
    return round(totalPrice, 2)

if __name__ == "__main__":
    # keep asking the user until they enter valid numbers
    while True:
        try:
            # get the price from the user and convert to float
            price = float(input("Enter the original price (e.g., 100.99): "))
            # get the discount percentage as an integer
            discount = int(input("Enter the discount (Only integers, e.g., 15): "))
            # print the final price after applying the discount
            print(f"Price with discount: ${discountCalc(price, discount)}")
            break
        except ValueError:
            # tell the user the input was not valid and ask again
            print("Please enter valid numbers")
