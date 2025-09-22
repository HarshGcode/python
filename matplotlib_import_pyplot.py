from matplotlib import pyplot as plt
import random

# Generate x-values (1 to 12)
numbers_a = range(1, 13)

# Generate 12 random y-values from 0 to 999
numbers_b = random.sample(range(1000), 12)

# Create the plot with x and y values
plt.plot(numbers_a, numbers_b)

# Display the plot
plt.show()
