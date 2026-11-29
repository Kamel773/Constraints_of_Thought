import cadquery as cq

# Plate dimensions
length = 1.5
width = 0.017559
height = 0.546823

# Hole parameters
hole_dia = 0.301003
num_holes = 3
hole_spacing = hole_dia + 0.050167
first_hole_x = 0.446488
first_hole_y = 0.050167

# Build the plate
plate = cq.Workplane('XY').box(length, width, height)

# Calculate Y position (centered on width)
y_pos = 0  # Plate is symmetric in width; holes through the center

# Calculate Z positions (CadQuery box is centered on Z, so top edge is at +height/2)
z_top = height / 2
hole_z = z_top - first_hole_y

# X positions for holes
hole_x_positions = [first_hole_x + i * hole_spacing - length / 2 for i in range(num_holes)]

# Drill the holes
holes = plate.faces('>Z').workplane(centerOption='CenterOfMass')
for x in hole_x_positions:
    holes = holes.pushPoints([(x, y_pos)]).hole(hole_dia)
result = holes

# Rotate 180 degrees about Z-axis
result = result.rotate((0,0,0), (0,0,1), 180)

result.val().exportStl("MCTS_with_Const.stl")