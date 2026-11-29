import cadquery as cq
import math

# Step 1: Create the base rectangle
base_length = 1.40217
base_width = 0.062517
base_height = 0.75
result = cq.Workplane("XY").box(base_length, base_width, base_height)

# Step 2: Create second rectangle on top of base
second_length = 1.27174
second_width = 0.103421
second_height = 0.75
second_z = base_height / 2 + second_height / 2
result = result.union(
    cq.Workplane("XY")
    .box(second_length, second_width, second_height)
    .translate((0, 0, second_z))
)

# Step 3: Create vertically oriented isosceles trapezoid on top of second rectangle
trap_base = 1.33696
trap_top = 1.33696 - 0.05  # Slightly smaller than base
trap_height = 0.75
trap_width = second_width + 0.03  # Slightly longer than second rectangle
# Calculate the points for the trapezoid profile (centered on X axis)
x_base = trap_base / 2
x_top = trap_top / 2
y = trap_height / 2
trapezoid_points = [
    (-x_base, -y),
    (x_base, -y),
    (x_top, y),
    (-x_top, y),
    (-x_base, -y)
]
# Extrude the trapezoid profile along Y to form the prism
trapezoid = (
    cq.Workplane("XZ")
    .polyline(trapezoid_points)
    .close()
    .extrude(trap_width)
)
# Position the trapezoid on top of the second rectangle
trap_z = base_height + second_height + trap_height / 2 - trap_height / 2
trap_y = 0  # Centered on Y
trap_x = 0  # Centered on X
trapezoid = trapezoid.translate((trap_x, trap_y, base_height + second_height))
result = result.union(trapezoid)

result.val().exportStl("MCTS_with_CoT.stl")