from cadquery import cq

# Define the base length and height of the isosceles triangle
base_length = 0.95149
height = 0.15482

# Define the extrusion length
extrusion_length = 0.11183

# Create an isosceles triangle with the specified base and height
triangle = cq.Workplane("XY").moveTo(-base_length/2, 0).lineTo(base_length/2, 0).lineTo(0, height).close()

# Extrude the isosceles triangle to form a 3D object
result = triangle.extrude(extrusion_length)

# Export the 3D object as an STL file
result.val().exportStl("Const.stl")