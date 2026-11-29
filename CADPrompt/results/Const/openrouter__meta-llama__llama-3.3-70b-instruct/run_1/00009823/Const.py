from cadquery import cq

# Define the parameters
num_sides = 6
side_length = 1.5
extrusion_height = 0.016238

# Create a hexagonal base plate
hexagon = cq.Workplane('XY').polygon(num_sides, side_length)

# Extrude the hexagonal base plate to form a 3D hexagonal prism
prism = hexagon.extrude(extrusion_height)

# Export the 3D hexagonal prism as an STL file
prism.val().exportStl('Const.stl')