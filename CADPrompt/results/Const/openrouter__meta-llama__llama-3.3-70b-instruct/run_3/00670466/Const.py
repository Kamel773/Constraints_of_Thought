from cadquery import cq

# Define the base length of the isosceles triangle
base_length = 0.150756

# Define the height of the isosceles triangle
height = 1.5

# Define the extrusion height for the 3D object
extrusion_height = 0.188445

# Create an isosceles triangle with the given base and height
triangle = cq.Workplane('XY').polygon(3, base_length, False)

# Extrude the triangle to form a 3D object
triangle = triangle.extrude(extrusion_height)

triangle.val().exportStl("Const.stl")