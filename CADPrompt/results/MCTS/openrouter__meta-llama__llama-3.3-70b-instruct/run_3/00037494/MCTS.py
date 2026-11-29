from cadquery import cq

# Create a sketch of a square with dimensions 0.23077 by 0.23077 units in the X-Z plane.
result = cq.Workplane("XZ").rect(0.23077, 0.23077)

# Extrude the square sketch 0.75 units along the Y-axis to create the outer pipe shape.
result = result.extrude(0.75)

# Create a sketch of a smaller square with dimensions 0.18462 by 0.18462 units, centered at the same point as the original square, to define the inner pipe shape.
inner_square = cq.Workplane("XZ").rect(0.18462, 0.18462)

# Extrude this smaller square negatively along the Y-axis by 0.75 units to create a hole in the original extrusion.
result = result.cut(inner_square.extrude(-0.75))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")