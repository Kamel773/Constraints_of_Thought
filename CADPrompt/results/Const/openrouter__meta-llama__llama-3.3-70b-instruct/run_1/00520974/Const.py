from cadquery import cq

# Create a square base with 0.25 units side length.
result = cq.Workplane("XY").rect(0.25, 0.25)

# Extrude the square base to a length of 0.5 units.
result = result.extrude(0.5)

# Save the result as an STL file
result.val().exportStl("Const.stl")