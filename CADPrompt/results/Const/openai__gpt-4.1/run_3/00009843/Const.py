import cadquery as cq
import math

# Step 1: Create the first rectangular base
base_length = 1.40217
base_width = 0.062517
base_height = 0.75

base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Step 2: Create the second rectangle, slightly smaller, and place it on top of the first, centered
second_length = 1.27174
second_width = 0.103421
second_height = 0.75

# Calculate offset to center the second rectangle on the first in x-axis
offset_x = 0  # Centered in X
offset_y = 0  # Centered in Y

second = (
    cq.Workplane("XY")
    .translate((offset_x, offset_y, base_height))
    .rect(second_length, second_width)
    .extrude(second_height)
)

# Step 3: Create the isosceles trapezoidal prism and place it on top of the second rectangle
trap_base_width = 1.33696   # base width (bottom of trapezoid)
trap_top_width = trap_base_width - 0.05  # top width, slightly shorter than the base width
trap_height = 0.75  # height/depth of the prism
trap_angle_deg = 72  # Angle at each leg (base to side)

# The trapezoid's base is wider than the second rectangle's width, as required
trap_y_height = 0.103  # height of the trapezoid in Y (from base to top edge)
trap_z = base_height + second_height  # Placed atop the second rectangle

# Coordinates for the 4 points of the isosceles trapezoid in XY plane
trap_base_y = -trap_y_height / 2
trap_top_y = trap_y_height / 2
trap_base_left = -trap_base_width / 2
trap_base_right = trap_base_width / 2
trap_top_left = -trap_top_width / 2
trap_top_right = trap_top_width / 2

trapezoid_pts = [
    (trap_base_left, trap_base_y),   # bottom left
    (trap_base_right, trap_base_y),  # bottom right
    (trap_top_right, trap_top_y),    # top right
    (trap_top_left, trap_top_y)      # top left
]

trapezoid = (
    cq.Workplane("XY")
    .translate((0, 0, trap_z))
    .polyline(trapezoid_pts)
    .close()
    .extrude(trap_height)
)

# Combine all parts
final = base.union(second).union(trapezoid)

# Export to STL
final.val().exportStl("Const.stl")