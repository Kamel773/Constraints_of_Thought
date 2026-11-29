from cadquery import cq

# Create a sketch of a square with dimensions 0.23077 by 0.23077 units in the X-Z plane.
result = cq.Workplane("XZ").rect(0.23077, 0.23077)

# Extrude the sketch of the square 0.75 units along the Y-axis to create the outer wall of the rectangular pipe.
result = result.extrude(0.75)

# Create a sketch of a square with dimensions 0.18462 by 0.18462 units in the X-Z plane, centered at the same point as the original square, to define the inner hole of the rectangular pipe.
hole = cq.Workplane("XZ").rect(0.18462, 0.18462).extrude(-0.75)

# Cut the hole from the outer wall to create the rectangular pipe.
result = result.cut(hole)

# Save the result as an STL file.
result.val().exportStl("MCTS.stl")