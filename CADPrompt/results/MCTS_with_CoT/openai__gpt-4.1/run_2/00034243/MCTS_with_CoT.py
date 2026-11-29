import cadquery as cq
import math

# Parameters
main_diameter = 1.5
main_radius = main_diameter / 2
main_height = 0.1
hole_diameter = 0.1124
hole_radius = hole_diameter / 2
padding = 0.041187

# Calculate offset for holes
offset = main_radius - hole_radius - padding

# Hole positions in a square layout
positions = [
    ( offset,  offset),
    (-offset,  offset),
    (-offset, -offset),
    ( offset, -offset)
]

# Step 1: Create main cylinder
result = cq.Workplane("XY").circle(main_radius).extrude(main_height)

# Step 2: Create the four hole cylinders (for subtraction)
hole_cyls = cq.Workplane("XY")
for x, y in positions:
    hole_cyls = hole_cyls.union(
        cq.Workplane("XY").center(x, y).circle(hole_radius).extrude(main_height + 0.02)
    )

# Step 3: Subtract holes from main cylinder
result = result.cut(hole_cyls)

# Step 4: Rotate the part 45 deg around Z-axis (cylinder axis)
result = result.rotate((0,0,0), (0,0,1), 45)

# Rotate 90 degrees about Y-axis
result = result.rotate((0,0,0), (0,1,0), 90)

# Adjust to center in 3D space: move so that center of the solid is at (0,0,0)
# After rotation, the cylinder axis is along X, so shift by -main_height/2 in X
offset_vec = (-main_height/2, 0, 0)
result = result.translate(offset_vec)

# Export
result.val().exportStl("MCTS_with_CoT.stl")