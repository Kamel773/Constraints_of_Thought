from cadquery import cq

cq = cq

# Step 1: Create the main cylinder
main_cylinder = cq.Workplane("XY").circle(0.75).extrude(0.1)

# Step 2: Calculate the position of the holes
hole_diameter = 0.1124
hole_radius = hole_diameter / 2
main_cylinder_radius = 0.75
padding = 0.041187
hole_offset = main_cylinder_radius - hole_radius - padding

# Create the holes
holes = (
    cq.Workplane("XY")
    .pushPoints([(hole_offset, hole_offset), (-hole_offset, hole_offset), (-hole_offset, -hole_offset), (hole_offset, -hole_offset)])
    .circle(hole_radius).extrude(-0.1)
)

# Combine the main cylinder and the holes
result = main_cylinder.cut(holes)

# Step 3: Rotate the configuration by 45 degrees around the Z-axis
result = result.rotate((0, 0, 1), (0, 0, 0), 45)

# Rotate the part 90 degrees around the Y-axis
result = result.rotate((0, 1, 0), (0, 0, 0), 90)

# Center the part
result = result.translate((0, 0, -0.05))

# Export to STL file
result.val().exportStl("MCTS.stl")