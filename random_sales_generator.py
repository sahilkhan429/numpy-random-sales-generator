
import numpy as np

# Create a random number generator
rng = np.random.default_rng(42)

# Generate sales data for four products over seven days
sales = rng.integers(50, 300, size=(4, 7))

# Generate random product prices
prices = rng.uniform(10, 100, size=4)

# Calculate total sales for each product
product_totals = np.sum(sales, axis=1)

# Sort product totals in ascending order
sorted_totals = np.sort(product_totals)

# Sort product totals in descending order
descending_totals = np.sort(product_totals)[::-1]

# Generate product IDs with duplicate values
product_ids = np.array([
    101, 102, 101, 103, 102, 104, 105, 104
])

# Find unique product IDs and their frequencies
unique_ids, counts = np.unique(
    product_ids,
    return_counts=True
)

# Display results
print("Generated Sales Data:")
print(sales)

print("\nProduct Prices:")
print(prices)

print("\nProduct Sales Totals:")
print(product_totals)

print("\nAscending Order:")
print(sorted_totals)

print("\nDescending Order:")
print(descending_totals)

print("\nUnique Product IDs:")
print(unique_ids)

print("\nProduct ID Frequencies:")
print(counts)
