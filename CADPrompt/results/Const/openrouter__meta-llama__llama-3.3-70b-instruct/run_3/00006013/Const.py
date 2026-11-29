from cadquery import cq

# Define the dimensions
length = 0.42
width = 0.75
extrusion_height = 0.015

# Create a rectangular base plate
result = cq.Workplane("XY").rect(length, width)

# Extrude the rectangular base plate to create a 3D object
result = result.extrude(extrusion_height)

# Export the result as an STL file
result.val().exportStl("Const.stl")