from cadquery import cq

# Create a rectangle with a height of 0.5 units and a width of 0.75 units as the base sketch.
result = cq.Workplane("XY").rect(0.75, 0.5)

# Extrude the rectangle to a depth of 0.25 units to form a 3D object.
result = result.extrude(0.25)

# Create a square cutout with sides of 0.25 units and position it such that its top edge aligns with the center of the top edge of the rectangle, extending downward to about the center of the rectangle.
cutout = cq.Workplane("XY").rect(0.25, 0.25).translate((0.75/2 - 0.25/2, 0.5/2 - 0.25)).extrude(0.25)

# Cut out the square from the 3D object.
result = result.cut(cutout)

# Verify the dimensions and positioning of the cutout and the extruded object to ensure they match the specified requirements.
result.val().exportStl("MCTS.stl")