from cadquery import cq

# Step 1: Draw a sketch of a circle with a specified diameter
result = cq.Workplane("XY").circle(1.5 / 2).extrude(0.113636)

# Step 2 & 3: Extrude the circle vertically to form a solid cylinder and create a circular hole at the center of the cylinder
result = result.faces("<Z").hole(0.738636 / 2)

# Save the output as an STL file
result.val().exportStl("Const.stl")