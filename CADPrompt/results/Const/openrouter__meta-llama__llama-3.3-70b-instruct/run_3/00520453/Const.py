from cadquery import cq

# Define the base length and height of the isosceles triangle
base_length = 0.95149
height = 0.15482

# Create an isosceles triangle with the given base and height
triangle = cq.Workplane("XY").moveTo(-base_length/2, 0).lineTo(base_length/2, 0).lineTo(0, height).close()

# Extrude the triangle to form a 3D object
extruded_shape = triangle.extrude(0.11183)

# Save the resulting 3D object as an STL file
result = extruded_shape.val()
result.exportStl("Const.stl")