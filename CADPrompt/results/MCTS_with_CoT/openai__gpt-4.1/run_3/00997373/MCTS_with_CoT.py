import cadquery as cq

# Dimensions
length = 1.5
width = 0.016304
height = 1.22283
hole_diameter = 0.130435
hole_radius = hole_diameter / 2
hole_spacing = 0.195652
first_hole_from_left = 0.433378
num_holes = 3

# Create base solid
result = cq.Workplane('XY').box(length, width, height, centered=(True, True, False))

# Calculate y position (width direction): always centered
hole_y = 0
# The bottom of the box is at Z=0, so Z runs from 0 to height
# Holes go through the height, so we drill along Z

# Calculate X positions for holes (along length)
hole_x_positions = [first_hole_from_left + i * hole_spacing for i in range(num_holes)]
hole_x_positions = [x - length/2 for x in hole_x_positions]  # shift to model coordinates (centered at 0)

# Drill holes
for x in hole_x_positions:
    result = result.faces('>Z').workplane(origin=(x, hole_y)).hole(hole_diameter, height)

result.val().exportStl("MCTS_with_CoT.stl")