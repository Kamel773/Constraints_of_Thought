from cadquery import cq

# Create a square base with side length 0.25 units.
result = cq.Workplane("XY").rect(0.25, 0.25)

# Extrude the square base to a length of 0.5 units.
result = result.extrude(0.5)

# Export the result as an STL file
result.val().exportStl("Const.stl")