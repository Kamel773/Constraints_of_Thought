import cadquery as cq

# Plate dimensions
length = 1.5
width = 0.017559
height = 0.546823

# Hole parameters
hole_diameter = 0.301003
hole_radius = hole_diameter / 2
num_holes = 3
hole_spacing = hole_diameter + 0.050167
first_hole_x = 0.446488
first_hole_y = 0.050167

# Create the plate
result = cq.Workplane('XY').box(length, width, height)

# Calculate Y coordinate for holes (centered along width)
hole_center_y = (width / 2)

# Calculate Z coordinate for holes (distance from top edge)
hole_center_z = (height / 2) - first_hole_y

# Create the holes
for i in range(num_holes):
    x = (-length / 2) + first_hole_x + i * hole_spacing
    result = result.faces('>Y').workplane(centerOption='CenterOfMass').pushPoints([(x, hole_center_z)]).hole(hole_diameter)

# Rotate 180 degrees around Z axis
result = result.rotate((0,0,0), (0,0,1), 180)

result.val().exportStl("MCTS_with_Const.stl")