import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

# Initial positions of points A, B, C, D, E
A = np.array([1, 5])
B = np.array([2, 5])
C = np.array([3, 5])
D = np.array([4, 5])
E = np.array([5, 5])

# Calculate control points for the initial Bézier curve
control_points_x = [A[0], B[0], C[0], D[0], E[0]]
control_points_y = [A[1], B[1], C[1], D[1], E[1]]

# Create the Bézier curve function
def bezier(t, control_points):
    n = len(control_points) - 1
    result = np.zeros_like(control_points[0])
    for i in range(n + 1):
        result = result.astype(control_points[0].dtype) + (
            control_points[i] * np.math.comb(n, i) * (1 - t)**(n - i) * t**i
        )
    return result

# Create the figure and axis
fig, ax = plt.subplots()

# Plot the original points
points, = ax.plot([], [], marker='o', linestyle='', color='red', label='Moving Points')
points.set_data([], [])

# Lines between A, B, B, C, C, D, D, E
link1, = ax.plot([], [], linestyle='--', color='gray', label='Link (G to A)')
link2, = ax.plot([], [], linestyle='--', color='gray', label='Link (A to C)')
link3, = ax.plot([], [], linestyle='--', color='gray', label='Link (C to U)')
link4, = ax.plot([], [], linestyle='--', color='gray', label='Link (U to C)')

# Additional links between A and E, B and D
link_ae, = ax.plot([], [], linestyle='-', color='red', label='Link (G to C)')
link_bd, = ax.plot([], [], linestyle='-', color='red', label='Link (A to U)')


# Text annotations for points
annotations = [ax.text(*A, 'G', ha='right', va='bottom'),
               ax.text(*B, 'A', ha='right', va='bottom'),
               ax.text(*C, 'C', ha='right', va='bottom'),
               ax.text(*D, 'U', ha='right', va='bottom'),
               ax.text(*E, 'C', ha='right', va='bottom')]

# Set axis limits
ax.set_xlim(0, 6)
ax.set_ylim(0, 6)

# Update function for each frame of the animation
def update(frame):
    t = frame / 100.0  # Adjust the range based on your animation requirements

    if t < 0.33:
        # Initial step (everyone with 5 as ordinate)
        C[1] = 5
        B[1] = 5
        D[1] = 5

        # Reset positions of the additional links
        link_ae.set_data([], [])
        link_bd.set_data([], [])
    elif t < 0.66:
        # 2nd step (C moving down)
        C[1] = 5 - 3 * (t - 0.33)
        B[1] = 5
        D[1] = 5
        # Reset positions of the additional links
        link_ae.set_data([], [])
        link_bd.set_data([B[0], D[0]], [B[1], D[1]])
    else:
        # Final step (B and D moving down, C moving further down)
        C[1] = 2 - 3 * (t - 0.66)
        B[1] = 5 - 2 * (t - 0.66)
        D[1] = 5 - 2 * (t - 0.66)

        # Update positions of the additional links
        link_ae.set_data([A[0], E[0]], [A[1], E[1]])
        link_bd.set_data([B[0], D[0]], [B[1], D[1]])

    # Update control points for the Bézier curve
    control_points_y = [A[1], B[1], C[1], D[1], E[1]]

    # Calculate the new positions of the curve points
    curve_points = [bezier(t, control_points_x), bezier(t, control_points_y)]

    # Update positions of the red points
    points.set_data([A[0], B[0], C[0], D[0], E[0]],
                    [A[1], B[1], C[1], D[1], E[1]])

    # Update positions of the lines between points
    link1.set_data([A[0], B[0]], [A[1], B[1]])
    link2.set_data([B[0], C[0]], [B[1], C[1]])
    link3.set_data([C[0], D[0]], [C[1], D[1]])
    link4.set_data([D[0], E[0]], [D[1], E[1]])

    # Update positions of the text annotations
    for i, annotation in enumerate(annotations):
        annotation.set_position((points.get_data()[0][i], points.get_data()[1][i]))

    return points, link1, link2, link3, link4, link_ae, link_bd, *annotations

# Create the animation
animation = FuncAnimation(fig, update, frames=100, interval=50, blit=True)

# Show the plot
plt.show()
