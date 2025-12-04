import matplotlib.pyplot as plt
'''
# Data
x = [1, 2, 3, 4, 5]
y = [10, 15, 13, 18, 16]

# Plot
plt.plot(x, y, marker='o', linestyle='-', color='b', label='Sales')
plt.title("Line Chart Example")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()
plt.grid(True)
plt.show()

'''
'''
#bar chart
import matplotlib.pyplot as plt

# Data
categories = ['Apples', 'Bananas', 'Cherries', 'Dates']
values = [40, 25, 30, 15]

# Plot
plt.bar(categories, values, color='orange')
plt.title("Bar Chart Example")
plt.xlabel("Fruits")
plt.ylabel("Quantity Sold")
plt.show()

'''

#scatter plot
import matplotlib.pyplot as plt

# Data
x = [5, 7, 8, 10, 12, 14, 16, 18]
y = [7, 10, 9, 13, 14, 17, 18, 20]

# Plot
plt.scatter(x, y, color='green')
plt.title("Scatter Plot Example")
plt.xlabel("Study Hours")
plt.ylabel("Marks Scored")
plt.show()

