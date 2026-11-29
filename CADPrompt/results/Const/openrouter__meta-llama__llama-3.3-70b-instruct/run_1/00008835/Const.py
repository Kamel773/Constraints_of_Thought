from cadquery import cq

# Create a square base with specified dimensions
result = cq.Workplane("XY").rect(0.02812, 0.02812)

# Perform an extrusion of the square base to create a 3D object
result = result.extrude(0.75)

# Save the output as an STL file
result.val().exportStl("Const.stl")