from typing import List, Tuple, Dict, Set
import numpy as np
from collections import deque 
import matplotlib.pyplot as plt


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
        (x+1, y), (x-1, y),    # Right, Left
        (x, y+1), (x, y-1),    # Up, Down
        #(x+1, y+1), (x-1, y-1),# Diagonal: Right-Up, Left-Down
        #(x+1, y-1), (x-1, y+1) # Diagonal: Right-Down, Left-Up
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
# 4. Main BFS Algorithm
# ----------------------
def find_path_bfs(grid: np.ndarray, start: Tuple[int, int], goal: Tuple[int, int]) -> List[Tuple[int, int]]:
    """
    BFS implementation to find the shortest path in an unweighted grid.
    
    Args:
        grid: 2D numpy array (0 = free space, 1 = obstacle)
        start: (x, y) position of the start node
        goal: (x, y) position of the goal node
    
    Returns:
        List of (x, y) positions for the shortest path (empty list if no path exists)
    """
    # Step 1: Initialize BFS components
    start_node = create_node(position=start, parent=None)
    open_queue = deque([start_node])  # FIFO queue for nodes to explore (BFS core)
    closed_set = set([start])         # Track visited nodes (avoid reprocessing)

    # Step 2: BFS main loop
    while open_queue:
        # Dequeue the front node (oldest node—FIFO behavior)
        current_node = open_queue.popleft()
        current_pos = current_node["position"]

        # Step 3: Check if goal is reached
        if current_pos == goal:
            return reconstruct_path(current_node)

        # Step 4: Explore all valid neighbors
        for neighbor_pos in get_valid_neighbors(grid, current_pos):
            # Skip if neighbor was already visited
            if neighbor_pos not in closed_set:
                # Create neighbor node (link to current node as parent)
                neighbor_node = create_node(position=neighbor_pos, parent=current_node)
                # Enqueue neighbor and mark as visited
                open_queue.append(neighbor_node)
                closed_set.add(neighbor_pos)

    # Step 5: No path found (queue is empty)
    return []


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
        plt.plot(path_np[:, 1], path_np[:, 0], "b-", linewidth=3, label="Shortest Path (BFS)")
        plt.plot(path[0][1], path[0][0], "go", markersize=15, label="Start")
        plt.plot(path[-1][1], path[-1][0], "ro", markersize=15, label="Goal")

    # Add labels and formatting
    plt.grid(True, linestyle="--", alpha=0.7)
    plt.legend(fontsize=12)
    plt.title("Breadth-First Search (BFS) Pathfinding Result", fontsize=14)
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
    #
    # ## 2. Left diagonal of the 'A' (top-center → bottom-left: from (3,10) to (9,4))
    # for x in range(3, 10):  # x runs from 3 to 9 (top to mid-left)
    #     y = 13 - x  # Calculates left diagonal: x increases → y decreases
    #     grid[x, y] = 1
    # #
    # ## 3. Right diagonal of the 'A' (top-center → bottom-right: from (3,10) to (9,16))
    # for x in range(3, 10):  # x runs from 3 to 9 (top to mid-right)
    #     y = x + 7  # Calculates right diagonal: x increases → y increases
    #     grid[x, y] = 1
    # #
    # ## 4. Crossbar of the 'A' (connects left/right diagonals at x=8, y=5→15)
    # grid[8, 5:16] = 1  # x=8 (fixed row), y=5→15 (spans between diagonals)


    # # tro
    # grid[0:10, 10] = 1  # Vertical wall (rows 5-14, column 10)
    # grid[6, 0:8] = 1   # Horizontal wall (row 5, columns 5-14)
    #
    # for x in range(3, 10):  # x runs from 3 to 9 (top to mid-right)
    #     y = x + 7  # Calculates right diagonal: x increases → y increases
    #     grid[x, y] = 1
    #
    # for y in range(3, 10):  # x runs from 3 to 9 (top to mid-right)
    #     x = y + 7  # Calculates right diagonal: x increases → y increases
    #     grid[x, y] = 1

    # Scenario A: Narrow corridor (vertical wall with one gap)
    # grid[:, 10] = 1          # Vertical wall across the whole grid
    # grid[10, 10] = 0         # Single gap in the wall (corridor passage)

    # Scenario B: Maze-like structure (multiple walls)
    # Horizontal walls (with intentional gaps)
    grid[:, :] = 1  # Start as all obstacles (maze walls)

    # Carve open area around start and goal (so they are not trapped)
    grid[2, 2] = 0
    grid[18, 18] = 0

    # Carve a guaranteed winding corridor from Start (2,2) to Goal (18,18)
    # Segment 1: go right from (2,2) to (2,6)
    grid[2, 2:7] = 0
    # Segment 2: go down from (2,6) to (6,6)
    grid[2:7, 6] = 0
    # Segment 3: go right from (6,6) to (6,13)
    grid[6, 6:14] = 0
    # Segment 4: go down from (6,13) to (10,13)
    grid[6:11, 13] = 0
    # Segment 5: go left from (10,13) to (10,8)
    grid[10, 8:14] = 0
    # Segment 6: go down from (10,8) to (14,8)
    grid[10:15, 8] = 0
    # Segment 7: go right from (14,8) to (14,16)
    grid[14, 8:17] = 0
    # Segment 8: go down from (14,16) to (18,16)
    grid[14:19, 16] = 0
    # Segment 9: go right from (18,16) to (18,18)
    grid[18, 16:19] = 0



    # Step 3: Define start and goal positions
    start_pos = (2, 2)   # Start at (x=2, y=2)
    goal_pos = (18, 18)  # Goal at (x=18, y=18)

    # Step 4: Run BFS to find the shortest path
    shortest_path = find_path_bfs(grid, start_pos, goal_pos)

    # Step 5: Print result and visualize
    if shortest_path:
        print(f"Shortest path found! Number of steps: {len(shortest_path) - 1}")  # Steps = nodes - 1
        visualize_path(grid, shortest_path)
    else:
        print("No valid path exists between start and goal.")
