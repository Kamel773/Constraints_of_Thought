from cadquery import cq

cq = cq

# Create the main cylinder
main_cylinder = cq.Workplane('XY').circle(0.75).extrude(0.1)

# Calculate the offset for the holes
offset = 0.75 / 2 - 0.0562 - 0.041187

# Create the holes
holes = (
    cq.Workplane('XY')
    .pushPoints([(offset, offset), (-offset, offset), (-offset, -offset), (offset, -offset)])
    .circle(0.0562).extrude(-0.1)
)

# Combine the main cylinder and the holes
result = main_cylinder.cut(holes)

# Rotate the entire configuration by 45 degrees
result = result.rotate((0, 0, 1), (0, 0, 0), 45)

# Rotate the part 90 degrees around the Y-axis
result = result.rotate((0, 1, 0), (0, 0, 0), 90)

# Center the part properly in the 3D space
result = result.translate((0, 0, -0.05))

# Save the result as an STL file
result.val().exportStl('CoT_RS.stl')