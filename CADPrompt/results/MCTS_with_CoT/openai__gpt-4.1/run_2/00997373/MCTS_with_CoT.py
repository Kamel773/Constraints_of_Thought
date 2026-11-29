import cadquery as cq

# Dimensions
length = 1.5
width = 0.016304
height = 1.22283
hole_diameter = 0.130435
hole_spacing = 0.195652
first_hole_offset = 0.433378
num_holes = 3

# Create the base rectangular solid
result = cq.Workplane('XY').box(length, width, height, centered=(True, True, True))

# Calculate X (length) and Y (width) center positions
x_left_edge = -length/2
hole_x = x_left_edge + first_hole_offset
hole_y = 0  # Centered in width
# Calculate Z positions for holes (aligned along height)
z_bottom = -height/2
hole_centers = []
for i in range(num_holes):
    z = z_bottom + hole_spacing * i
    hole_centers.append((hole_x, hole_y, z))

# Cut the three holes through the width at specified positions
for center in hole_centers:
    result = result.faces('>XZ').workplane(centerOption='CenterOfMass').pushPoints([(center[0], center[2])]).hole(hole_diameter, depth=width+0.01)

result.val().exportStl("MCTS_with_CoT.stl")