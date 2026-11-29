from cadquery import cq

cq = cq
# Create the main cylinder
main_cylinder = cq.Workplane("XY").circle(0.75).extrude(0.1)

# Calculate the offset for the holes
offset = 0.75 / 2 - 0.0562 - 0.041187

# Create the four holes
holes = (
    cq.Workplane("XY")
   .pushPoints([(offset, offset), (-offset, offset), (-offset, -offset), (offset, -offset)])
   .circle(0.0562).extrude(0.1)
)

# Subtract the holes from the main cylinder
result = main_cylinder.cut(holes)

# Rotate the result by 45 degrees around the Z-axis and then 90 degrees around the Y-axis
rotated_result = (
    result
   .rotate((0, 0, 1), (0, 0, 0), 45)
   .rotate((0, 1, 0), (0, 0, 0), 90)
   .translate((0, 0, -0.05))
)

# Export the result to an STL file
rotated_result.val().exportStl("ToT.stl")