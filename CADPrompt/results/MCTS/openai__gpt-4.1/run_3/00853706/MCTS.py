import cadquery as cq
import math

# Parameters
hex1_side = 1.15342
hex1_height = 0.249723
hex2_side = 0.865066
hex2_height = 0.199778
hex3_side = 0.576711
hex3_height = 0.099889
# For the triangle: effective radius is given as approx 0.228054 units (from side length formula)
triangle_radius = 0.228054
triangle_height = 0.079911

# Rotation angles in degrees for each layer to avoid vertex alignment
hex2_rot = 15         # Rotate second hexagon by 15 deg
hex3_rot = 30         # Rotate third hexagon by 30 deg
triangle_rot = 45     # Rotate triangle by 45 deg

# --- Helper function to get the top face center workplane ---
def workplane_on_top(result):
    # Select only the top face with the largest area (to avoid non-coplanar selection)
    top_face = max(result.faces("+Z").vals(), key=lambda f: f.Area())
    return cq.Workplane(obj=top_face).center(0, 0)

# Start with the base hexagon
result = (
    cq.Workplane("XY")
    .polygon(6, 2 * hex1_side * math.sin(math.pi/6))  # diameter from side length
    .extrude(hex1_height)
)

# Second hexagon (smaller, rotated, on top)
result = (
    workplane_on_top(result)
    .transformed(rotate=(0, 0, hex2_rot))
    .polygon(6, 2 * hex2_side * math.sin(math.pi/6))
    .extrude(hex2_height)
    .union(result)
)

# Third hexagon (smaller, rotated further, on top)
result = (
    workplane_on_top(result)
    .transformed(rotate=(0, 0, hex3_rot))
    .polygon(6, 2 * hex3_side * math.sin(math.pi/6))
    .extrude(hex3_height)
    .union(result)
)

# Triangle (on top, rotated)
result = (
    workplane_on_top(result)
    .transformed(rotate=(0, 0, triangle_rot))
    .polygon(3, 2 * triangle_radius)
    .extrude(triangle_height)
    .union(result)
)

# Export to STL
result.val().exportStl("MCTS.stl")