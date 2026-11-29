from cadquery import cq

# Create a sketch of a square with a length and width of 1.5 units each on the X-Y plane.
result = cq.Workplane("XY").rect(1.5, 1.5)

# Extrude the square sketch to a height of 0.1125 units to create the base of the object.
result = result.extrude(0.1125)

# Create a small cylindrical hole in the center of the square with a diameter of 0.15 units by extruding a circle of the same diameter from the center of the base of the object.
result = result.faces("+Z").hole(0.075)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")