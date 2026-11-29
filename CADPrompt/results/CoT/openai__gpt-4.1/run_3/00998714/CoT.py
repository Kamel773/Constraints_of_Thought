import cadquery as cq
import math

# Parameters
each_side = 0.929516
extrude_height = 0.3
semicircle_diam = 0.619677
semicircle_rad = semicircle_diam / 2

# Calculate triangle vertices (equilateral, pointing down)
h = each_side * math.sqrt(3) / 2
v1 = (0, -h/3)  # bottom vertex
v2 = (-each_side/2, h*2/3)  # top left
v3 = (each_side/2, h*2/3)   # top right

# The center of the semicircle is at (0, -h/3 - semicircle_rad)
semicircle_center = (0, -h/3 - semicircle_rad)

# Function to create points for a semicircle (from left to right, theta=pi to theta=0)
def semicircle_pts(center, radius, num_pts=32):
    return [
        (
            center[0] + radius * math.cos(math.pi - t),
            center[1] + radius * math.sin(math.pi - t)
        )
        for t in [i * math.pi / (num_pts-1) for i in range(num_pts)]
    ]

# --- Corrected main profile with polygon ---
w = (
    cq.Workplane("XY")
    .polyline([v2, v3, v1])  # define the triangle explicitly
    .close()
    .polyline(
        semicircle_pts(semicircle_center, semicircle_rad)
    )
    .close()
)

# Extrude
result = w.extrude(extrude_height)

# Export
result.val().exportStl("CoT.stl")
