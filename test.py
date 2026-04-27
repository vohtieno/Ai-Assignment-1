import pandas as pd
import matplotlib.pyplot as plt

# 1. Create the DataFrame
data = {
    'Fruit': ['Apple', 'Banana', 'Cherry', 'Date'],
    'Color': ['Red', 'Yellow', 'Red', 'Brown'],
    'Price': [1.20, 0.50, 2.50, 3.00]
}
df = pd.DataFrame(data)

# 2. Plotting
# We create a bar chart: X-axis is 'Fruit', Y-axis is 'Price'
# We can even use the 'Color' column to color the bars!
plt.figure(figsize=(8, 5))
plt.bar(df['Fruit'], df['Price'], color=df['Color'].str.lower())

# 3. Add labels and title
plt.title('Fruit Prices')
plt.xlabel('Fruit')
plt.ylabel('Price ($)')

# 4. Show the graph
plt.show()