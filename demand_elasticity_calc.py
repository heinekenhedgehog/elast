def calculate_elasticity():
    print("Price Elasticity of Demand Calculator (Midpoint Formula)")
    print("Enter the first point (Quantity1, Price1):")
    
    try:
        q1 = float(input("Quantity 1: "))
        p1 = float(input("Price 1: "))
        
        print("\nEnter the second point (Quantity2, Price2):")
        q2 = float(input("Quantity 2: "))
        p2 = float(input("Price 2: "))
    except ValueError:
        print("Error: Please enter valid numeric values.")
        return
    
    # Handle special cases first
    
    # 1. Perfectly inelastic demand (quantity doesn't change at all)
    if q1 == q2:
        print("\nPrice Elasticity of Demand: 0")
        print("The demand is PERFECTLY INELASTIC.")
        print("(Quantity demanded does not change when price changes)")
        return
    
    # 2. Perfectly elastic demand (price doesn't change)
    if p1 == p2:
        print("\nPrice Elasticity of Demand: ∞ (infinity)")
        print("The demand is PERFECTLY ELASTIC.")
        print("(Any price increase causes quantity demanded to drop to zero)")
        return
    
    # Regular midpoint elasticity calculation
    delta_q = q2 - q1
    mid_q = (q1 + q2) / 2
    percent_change_q = delta_q / mid_q * 100  # often shown as percentage
    
    delta_p = p2 - p1
    mid_p = (p1 + p2) / 2
    percent_change_p = delta_p / mid_p * 100
    
    elasticity = percent_change_q / percent_change_p
    abs_elasticity = abs(elasticity)
    
    print(f"\nPrice Elasticity of Demand: {elasticity:.3f}")
    print(f"(Absolute value: {abs_elasticity:.3f})")
    
    if abs_elasticity > 1:
        classification = "ELASTIC"
    elif abs_elasticity < 1:
        classification = "INELASTIC"
    else:
        classification = "UNIT ELASTIC"
    
    print(f"The demand for this good is {classification}.")

# Run the calculator
if __name__ == "__main__":
    while True:
        calculate_elasticity()
        again = input("\nCalculate another? (y/n): ").lower()
        if again != 'y':
            print("Goodbye!")
            break
        print("-" * 50)
