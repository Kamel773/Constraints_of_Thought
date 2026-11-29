from cadquery import cq

cq = cq
# Create a cylinder with a diameter of 1.5 units and an extrusion height of 0.1 units
main_cylinder = cq.Workplane("XY").circle(0.75).extrude(0.1)

# Create four smaller cylindrical holes
hole = cq.Workplane("XY").circle(0.0562).extrude(0.1)

# Calculate the offset distance for the holes
offset_distance = 0.75 / 2 - 0.0562 / 2 - 0.041187

# Create the holes at the calculated offset distances
holes = (
    hole.translate((offset_distance, offset_distance, 0)) +
    hole.translate((-offset_distance, offset_distance, 0)) +
    hole.translate((offset_distance, -offset_distance, 0)) +
    hole.translate((-offset_distance, -offset_distance, 0))
)

# Cut the holes from the main cylinder
result = main_cylinder.cut(holes)

# Rotate the entire configuration by 45 degrees
result = result.rotate((0, 0, 1), (0, 0, 0), 45)

# Rotate the part 90 degrees around the Y-axis
result = result.rotate((0, 1, 0), (0, 0, 0), 90)

# Adjust the position to center it properly in the 3D space
result = result.translate((0, 0, -0.05))

# Save the output as an STL file
result.val().exportStl("ToT.stl")