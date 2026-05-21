import numpy as np
import matplotlib.pyplot as plt

# 1D function with 3 hills
def f(x):
    return max(
        -(x - 4)**2  + 10,   # Hill 1
        -(x - 12)**2 + 16,   # Hill 2
        -(x - 20)**2 + 14,   # Hill 3
        -(x - 28)**2 + 22,   # Hill 4 (GLOBAL MAX)
        -(x - 36)**2 + 15    # Hill 5
    )

# Heuristic function (guides search; positive values encourage movement to the right, negative to the left)
def heuristic(x):
    return 0.0

# Hill climbing in 1D (simplified)
def hill_climb_1d(start, step=0.5, max_steps=20):
    x = start
    path = [x]

    for _ in range(max_steps):
        # Evaluate neighbors
        neighbors = [x - step, x + step]
        neighbors = [n for n in neighbors if 0 <= n <= 40]

        best_value = f(x) + heuristic(x)
        best_neighbor = x
        for n in neighbors:
            score = f(n) + heuristic(n)
            if score > best_value:
                best_value = score
                best_neighbor = n

        # If no improvement, stop
        if best_neighbor == x:
            print(f"Local maximum reached at x={x:.2f}, f(x)={f(x):.2f}")
            break

        # Move to best neighbor
        x = best_neighbor
        path.append(x)
        print(f"Move to x={x:.2f}, f(x)={f(x):.2f}")

    return path

# Plot the function and search path
def plot_search(path):
    xs = np.linspace(0, 40, 400)
    ys = [f(x) for x in xs]

    plt.plot(xs, ys, label='f(x)', color='blue')
    plt.scatter(path, [f(x) for x in path], color='red', s=50, label='Search Path')
    plt.xlabel('x')
    plt.ylabel('f(x)')
    plt.title('1D Hill Climbing with 5 Hills')
    plt.grid(True)
    plt.legend()
    plt.show()

# --- User can set starting point ---
start_point = float(input("Enter starting point (0-40): "))
path = hill_climb_1d(start_point, step=2, max_steps=20)
plot_search(path)
