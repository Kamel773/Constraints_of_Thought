from cadquery import cq

# Define the hexagonal prism parameters
num_sides = 6
side_length = 1.5
extrusion_height =0.016238

# Create a 2D hexagon shape with specified side length
hexagon = cq.Workplane('XY').polygon(num_sides, side_length)

# Extrude the 2D hexagon shape to create a 3D prism
prism = hexagon.extrude(extrusion_height)

# Apply CADQuery to generate the 3D hexagonal prism and export as an STL file
prism.val().exportStl("Const.stl")