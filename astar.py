from typing import List, Tuple, Dict, Set
import numpy as np
from collections import deque
import matplotlib.pyplot as plt
import heapq
from itertools import count
import math


def create_node(position: Tuple[int, int], parent: Dict = None) -> Dict:
    """
    Create a node for BFS (stores position and parent for path reconstruction).

    Args:
        position: (x, y) coordinates of the node in the grid
        parent: Reference to the previous node (default: None for start node)

    Returns:
        Dictionary containing node metadata
    """
    return {
        "position": position,  # (x, y) coordinates
        "parent": parent        # Trace back to start for path reconstruction
    }


def get_valid_neighbors(grid: np.ndarray, position: Tuple[int, int]) -> List[Tuple[int, int]]:
    """
    Get all valid neighboring positions (walkable, within grid bounds, no obstacles).
    Supports 8-directional movement (up/down/left/right + diagonals), but we use 4 now.

    Args:
        grid: 2D numpy array (0 = free space, 1 = obstacle)
        position: Current node's (x, y) position

    Returns:
        List of valid (x, y) neighbor positions
    """
    x, y = position
    rows, cols = grid.shape  # Grid dimensions (rows = x range, cols = y range)

    # All 8 possible movement directions
    possible_moves = [
        (x+1, y), (x-1, y),    # Down, UP
        (x, y+1), (x, y-1),    # Right, Left
    ]

    # Filter invalid moves (out of bounds or obstacles)
    valid_neighbors = []
    for nx, ny in possible_moves:
        # Check if neighbor is within grid limits and not an obstacle
        if 0 <= nx < rows and 0 <= ny < cols and grid[nx, ny] == 0:
            valid_neighbors.append((nx, ny))
    return valid_neighbors


def reconstruct_path(goal_node: Dict) -> List[Tuple[int, int]]:
    """
    Reconstruct the shortest path from start to goal by tracing parent nodes.

    Args:
        goal_node: The goal node (with parent pointers back to the start)

    Returns:
        List of (x, y) positions representing the start-to-goal path
    """
    path = []
    current_node = goal_node

    # Trace back from goal to start using parent pointers
    while current_node is not None:
        path.append(current_node["position"])
        current_node = current_node["parent"]

    # Reverse to get start-to-goal order (default is goal-to-start)
    return path[::-1]


# ----------------------
# 4. Main A* Algorithm
# ----------------------
def heuristic(a: Tuple[int, int], b: Tuple[int, int], heuristic_mode: str = "manhattan", w: float = 1.0)-> float:
    """
    Heuristic function for A* — estimates distance from node `a` to `b`.
    Supports: zero, manhattan, weighted_manhattan, euclidean, squared_euclidean.
    """
    #return abs(a[0] - b[0]) + abs(a[1] - b[1])

    #new method
    dx = abs(a[0] - b[0])
    dy = abs(a[1] - b[1])

    if heuristic_mode == "zero":
        return 0.0

    if heuristic_mode == "manhattan":
        return dx + dy

    if heuristic_mode == "weighted_manhattan":
        return w * (dx + dy)

    if heuristic_mode == "euclidean":
        return math.sqrt(dx * dx + dy * dy)

    if heuristic_mode == "squared_euclidean":
        return float(dx * dx + dy * dy)

    return dx + dy

def find_path_astar(grid: np.ndarray, start: Tuple[int, int], goal: Tuple[int, int], heuristic_mode: str = "manhattan",
    w: float = 1.0) -> Tuple[List[Tuple[int, int]], int]:
    """
    A* pathfinding algorithm — finds the shortest path using cost + heuristic.
    Returns:
      - path (list of positions)
      - nodes_explored (how many nodes were popped/expanded)
    """
    start_node = create_node(position=start, parent=None)

    open_heap = []  # Priority queue
    counter = count()  # Tie-breaker counter for heap items

    # Measure search effort
    nodes_explored = 0

    # Push the start node
    heapq.heappush(open_heap, (0, next(counter), start_node))  # (f_score, tie-breaker, node)

    g_costs: Dict[Tuple[int, int], float] = {start: 0}
    closed_set: Set[Tuple[int, int]] = set()

    while open_heap:
        _, _, current_node = heapq.heappop(open_heap)
        current_pos = current_node["position"]

        if current_pos in closed_set:
            continue
        closed_set.add(current_pos)

        nodes_explored += 1

        if current_pos == goal:
            return reconstruct_path(current_node), nodes_explored

        for neighbor_pos in get_valid_neighbors(grid, current_pos):
            tentative_g = g_costs[current_pos] + 1  # each move cost = 1

            if neighbor_pos in g_costs and tentative_g >= g_costs[neighbor_pos]:
                continue

            g_costs[neighbor_pos] = tentative_g
            f_score = tentative_g + heuristic(neighbor_pos, goal, heuristic_mode, w)

            neighbor_node = create_node(position=neighbor_pos, parent=current_node)
            heapq.heappush(open_heap, (f_score, next(counter), neighbor_node))

    return [], nodes_explored


# ----------------------
# 5. Path Visualization (Adapted from A* Example)
# ----------------------
def visualize_path(grid: np.ndarray, path: List[Tuple[int, int]]):
    """
    Visualize the grid, obstacles, start, goal, and shortest path.

    Args:
        grid: 2D numpy array (0 = free space, 1 = obstacle)
        path: List of (x, y) positions for the shortest path
    """
    plt.figure(figsize=(10, 10))
    plt.imshow(grid, cmap="binary")  # Binary colormap: 0=white (free), 1=black (obstacle)

    if path:
        # Convert path to numpy array for easy plotting
        path_np = np.array(path)
        # Plot path (blue line), start (green circle), goal (red circle)
        plt.plot(path_np[:, 1], path_np[:, 0], "b-", linewidth=3, label="Shortest Path (A*)")
        plt.plot(path[0][1], path[0][0], "go", markersize=15, label="Start")
        plt.plot(path[-1][1], path[-1][0], "ro", markersize=15, label="Goal")

    # Add labels and formatting
    plt.grid(True, linestyle="--", alpha=0.7)
    plt.legend(fontsize=12)
    plt.title("A* Pathfinding Result", fontsize=14)
    plt.show()


# ----------------------
# 6. Example Usage (Test the BFS Implementation)
# ----------------------
if __name__ == "__main__":
    # Step 1: Create a 20x20 grid (0 = free space, 1 = obstacle)
    grid = np.zeros((20, 20), dtype=int)  # Initialize all cells as free

    ## T shape
    ## Step 2: Add obstacles (matching the A* example for comparison)
    #grid[5:15, 10] = 1  # Vertical wall (rows 5-14, column 10)
    #grid[5, 5:15] = 1   # Horizontal wall (row 5, columns 5-14)

    # A shape
    # Step 2: Add obstacles to form an 'A' shape
    # 1. Vertical spine of the 'A' (center line, x=3 to 15, y=10)
    # grid[3:16, 10] = 1  # x=3→15 (covers rows 3 to 15), y=10 (fixed column)

    ## 2. Left diagonal of the 'A' (top-center → bottom-left: from (3,10) to (9,4))
    #for x in range(3, 10):  # x runs from 3 to 9 (top to mid-left)
    #    y = 13 - x  # Calculates left diagonal: x increases → y decreases
    #    grid[x, y] = 1
    #
    ## 3. Right diagonal of the 'A' (top-center → bottom-right: from (3,10) to (9,16))
    #for x in range(3, 10):  # x runs from 3 to 9 (top to mid-right)
    #    y = x + 7  # Calculates right diagonal: x increases → y increases
    #    grid[x, y] = 1
    #
    ## 4. Crossbar of the 'A' (connects left/right diagonals at x=8, y=5→15)
    grid[8, 5:16] = 1  # x=8 (fixed row), y=5→15 (spans between diagonals)


    # tro
    grid[0:10, 10] = 1  # Vertical wall (rows 5-14, column 10)
    grid[6, 0:8] = 1   # Horizontal wall (row 5, columns 5-14)

    for x in range(3, 10):  # x runs from 3 to 9 (top to mid-right)
        y = x + 7  # Calculates right diagonal: x increases → y increases
        grid[x, y] = 1

    for y in range(3, 10):  # x runs from 3 to 9 (top to mid-right)
        x = y + 7  # Calculates right diagonal: x increases → y increases
        grid[x, y] = 1



    # Step 3: Define start and goal positions
    start_pos = (2, 2)   # Start at (x=2, y=2)
    goal_pos = (18, 18)  # Goal at (x=18, y=18)

    # Step 4: Run A* to find the shortest path
    tests = [
        ("zero", 1.0),
        ("manhattan", 1.0),
        ("weighted_manhattan", 0.5),
        ("weighted_manhattan", 2.0),
        ("euclidean", 1.0),
        ("squared_euclidean", 1.0),
    ]

    for heuristic_mode, w in tests:
        shortest_path, nodes_explored = find_path_astar(grid, start_pos, goal_pos, heuristic_mode, w)

        # Step 5: Print result and visualize
        if shortest_path:
            print(
                f"Heuristic: {heuristic_mode}, w={w} | "
                f"Steps: {len(shortest_path) - 1} | Nodes explored: {nodes_explored}"
            )
            visualize_path(grid, shortest_path)
        else:
            print(
                f"Heuristic: {heuristic_mode}, w={w} | "
                f"No valid path exists. Nodes explored: {nodes_explored}"
            )