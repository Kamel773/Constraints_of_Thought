from cadquery import cq

# Create a square base with specified dimensions.
result = cq.Workplane("XY").rect(0.02812, 0.02812)

# Extrude the square base to create a 3D object.
result = result.extrude(0.75)

# Save the result as an STL file.
result.val().exportStl("Const.stl")