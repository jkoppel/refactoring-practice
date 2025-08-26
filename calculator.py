def calculate_total_price(price, tax_rate, discount_percent, quantity):
    if quantity <= 0:
        print("Error: Quantity must be positive")
        return None
    
    if price < 0:
        print("Error: Price cannot be negative")
        return None
        
    if tax_rate < 0:
        print("Error: Tax rate cannot be negative") 
        return None
        
    if discount_percent < 0 or discount_percent > 100:
        print("Error: Discount must be between 0 and 100")
        return None
    
    # Calculate subtotal
    subtotal = price * quantity
    
    # Apply discount
    discount_amount = subtotal * (discount_percent / 100.0)
    discounted_total = subtotal - discount_amount
    
    # Add tax
    tax_amount = discounted_total * tax_rate
    final_total = discounted_total + tax_amount
    
    return final_total

def main():
    # Test cases
    result1 = calculate_total_price(10.0, 0.08, 10.0, 2)
    if result1:
        print(f"Test 1 - Total: ${result1:.2f}")
    
    result2 = calculate_total_price(25.0, 0.15, 20.0, 3)  
    if result2:
        print(f"Test 2 - Total: ${result2:.2f}")
        
    result3 = calculate_total_price(-5.0, 0.08, 10.0, 1)
    if result3:
        print(f"Test 3 - Total: ${result3:.2f}")

if __name__ == "__main__":
    main()