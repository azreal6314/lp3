import numpy as np
import matplotlib.pyplot as plt

def gradient_descent(x, learning_rate, iterations):
    for i in range(iterations):
        gradient = 2 * (x + 3)
        x = x - learning_rate * gradient

        print(f"Iteration {i+1}: x = {x:.6f}, y = {(x+3)**2:.6f}")

    return x

# Initial parameters
x = 2
learning_rate = 0.1
iterations = 50

# Apply Gradient Descent
minimum_x = gradient_descent(x, learning_rate, iterations)

print("\nLocal Minimum:")
print("x =", minimum_x)
print("y =", (minimum_x + 3)**2)

def f(x):
    return (x + 3)**2

# Generate x values
x = np.linspace(-5, 3, 100)
y = f(x)

# Gradient Descent parameters
current_x = 2
learning_rate = 0.1
iterations = 50

x_values = [current_x]
y_values = [f(current_x)]

# Gradient Descent
for i in range(iterations):
    gradient = 2 * (current_x + 3)
    current_x = current_x - learning_rate * gradient

    x_values.append(current_x)
    y_values.append(f(current_x))

# Plot the function
plt.plot(x, y, label='y = (x+3)^2')

# Plot gradient descent steps
plt.plot(x_values, y_values, 'ro--', label='Gradient Descent')

# Mark minimum point
plt.scatter(-3, 0, color='green', s=100, label='Minimum (-3, 0)')

# Labels and title
plt.xlabel('x')
plt.ylabel('y')
plt.title('Gradient Descent Algorithm')
plt.legend()
plt.grid(True)

# Display graph
plt.show()