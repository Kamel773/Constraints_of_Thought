from cadquery import cq

# Define the dimensions
base_width = 0.75
base_height = 0.75
thickness = 0.03

# Create a right triangular base in the ZX plane
triangle = cq.Workplane('ZX').moveTo(0, 0).lineTo(base_width, 0).lineTo(0, base_height).close()

# Extrude the triangular base to a specified thickness
prism = triangle.extrude(thickness, combine=True)

# Center the triangular prism along the Y-axis
prism = prism.translate((0, -thickness/2, 0))

# Generate the CAD object using CADQuery with specified dimensions and orientation
result = prism.val()

# Export the result as an STL file
result.exportStl("Const.stl")