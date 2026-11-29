from cadquery import cq

# Create a right triangle base with specified dimensions
base_width = 0.20312
base_height = 0.20312
triangle = cq.Workplane('XY').lineTo(base_width, 0).lineTo(0, base_height).close()

# Extrude the triangle base to a specified height
extrusion_height = 0.75
result = triangle.extrude(extrusion_height)

# Rotate the resulting 3D object around the Y-axis by -90 degrees
rotated_result = result.rotate(cq.Vector(0,0,0), cq.Vector(0,1,0), -90)

# Save the output as an STL file
rotated_result.val().exportStl('Const.stl')