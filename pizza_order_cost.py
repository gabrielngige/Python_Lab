# ============================================================
# STEP 1: DEFINE THE PROBLEM
# ============================================================
# Program: Pizza Order Cost Calculator
# Purpose: Calculate the total cost of a pizza order based on
#          size, number of toppings, and delivery distance.
#
# Pricing Rules:
#   - Small pizza  : $8.00 base price
#   - Large pizza  : $12.00 base price
#   - Each topping : $1.00 per topping
#   - Delivery fee : $2.00 flat for the first 5 miles
#                    + $1.00 for each additional mile beyond 5
#   - Pickup (0 mi): No delivery fee
# ============================================================

# ============================================================
# STEP 2: DESIGN THE SOLUTION (Pseudocode)
# ============================================================
# 1. Prompt the user for:
#       a. Pizza size (small or large)
#       b. Number of extra toppings (integer)
#       c. Delivery distance in miles (float)
# 2. Determine base_cost using if-elif on pizza size
# 3. Calculate toppings_cost = number_of_toppings * 1.00
# 4. Calculate delivery_fee:
#       if distance == 0  -> fee = 0.00  (pickup)
#       elif distance <= 5 -> fee = 2.00
#       else               -> fee = 2.00 + (distance - 5) * 1.00
# 5. total = base_cost + toppings_cost + delivery_fee
# 6. Display a formatted order summary using an f-string
# ============================================================

# ============================================================
# STEP 3: IMPLEMENT THE SOLUTION
# ============================================================

# --- Section A: Gather user inputs ---
# input() reads a string from the keyboard; .strip().lower()
# removes extra whitespace and normalises capitalisation so
# "Small", "SMALL", and "small" all match our condition below.
size = input("Pizza size (small/large): ").strip().lower()

# int() converts the string input to a whole number for arithmetic
toppings = int(input("Number of extra toppings: "))

# float() allows the user to enter fractional miles e.g. 2.5
distance = float(input("Delivery distance in miles (0 for pickup): "))

# --- Section B: Determine base pizza cost ---
# if-elif checks the size string and assigns the corresponding price
if size == "small":
    base_cost = 8.00        # Small pizza base price
elif size == "large":
    base_cost = 12.00       # Large pizza base price
else:
    # Guard clause: reject any input that isn't small or large
    print("Invalid size entered. Please run the program again and enter 'small' or 'large'.")
    exit()

# --- Section C: Calculate toppings cost ---
# Each topping costs $1.00; multiply quantity by unit price
toppings_cost = toppings * 1.00

# --- Section D: Calculate delivery fee ---
# Nested conditions handle the three distance scenarios
if distance == 0:
    delivery_fee = 0.00                          # Pickup — no delivery charge
elif distance <= 5:
    delivery_fee = 2.00                          # Flat rate for up to 5 miles
else:
    delivery_fee = 2.00 + (distance - 5) * 1.00 # Flat rate + $1 per extra mile

# --- Section E: Sum the total cost ---
total = base_cost + toppings_cost + delivery_fee

# ============================================================
# STEP 4: DISPLAY THE RESULT
# ============================================================
# f-strings embed variables directly into the string at runtime.
# :.2f formats floats to exactly two decimal places (currency style).
print(f"\n========== Order Summary ==========")
print(f"Pizza size   : {size.capitalize():<6}  ${base_cost:.2f}")
print(f"Toppings     : {toppings} x $1.00  =  ${toppings_cost:.2f}")
print(f"Delivery fee : {distance} miles  =  ${delivery_fee:.2f}")
print(f"------------------------------------")
print(f"Total cost   :            ${total:.2f}")
print(f"====================================")
