from cadquery import cq

# Define the dimensions of the triangular base
base_length = 0.75
base_height = 0.75

# Define the extrusion thickness
extrusion_thickness = 0.03

# Create a right triangular base with specified dimensions
triangle = cq.Workplane('ZX').lineTo(base_length, 0).lineTo(0, base_height).lineTo(0, 0).close()

# Extrude the triangle to a specified thickness
prism = triangle.extrude(extrusion_thickness)

# Center the prism along the Y-axis
centered_prism = prism.translate((0, -extrusion_thickness/2, 0))

centered_prism.val().exportStl("Const.stl")