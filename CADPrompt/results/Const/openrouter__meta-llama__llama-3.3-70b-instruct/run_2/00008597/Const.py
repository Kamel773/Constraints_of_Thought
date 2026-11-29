from cadquery import cq

# Create a square base plate with a length and width of 1.5 units.
result = cq.Workplane("XY").rect(1.5, 1.5)

# Extrude the square base plate to a height of0.75units.
result = result.extrude(0.75)

# Save the result as an STL file
result.val().exportStl("Const.stl")