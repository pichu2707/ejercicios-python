# debug_example.py
def calculate_total(prices):
    total = 0

    for price in prices:
        total += price
        print("Current total:", total)

    return total


items = [10, 20, 30]
result = calculate_total(items)

print(f"Total: {result}")

input("Press Enter to finish...")
