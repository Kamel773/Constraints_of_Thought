import cadquery as cq

plate_length = 0.03547
plate_width = 1.27689
plate_height = 0.14188
hole_length = 0.03547
hole_width = 0.5677508
hole_height = 0.094585
holes_padding = 0.047292

# Compute center positions of holes along Y
total_holes_width = 2 * hole_width + holes_padding
y_edge_clearance = (plate_width - total_holes_width) / 2
hole1_y = - (holes_padding / 2 + hole_width / 2)
hole2_y = (holes_padding / 2 + hole_width / 2)

# The rectangle is extruded from center, so edge clearance is by design
x_edge_clearance = (plate_length - hole_length) / 2

# Create plate
plate = cq.Workplane('XY').box(plate_length, plate_width, plate_height)

# Cut two holes symmetrically along Y
top_face = plate.faces('+Z').workplane()
# First hole
wp1 = top_face.center(0, hole1_y).rect(hole_length, hole_width)
# Second hole
wp2 = wp1.center(0, hole2_y - hole1_y).rect(hole_length, hole_width)
# Cut both
result = wp2.cutBlind(-hole_height)

# Offset: center in Z, offset in Y by 0.111555
offset_y = 0.111555
offset_z = -plate_height / 2
result = result.translate((0, offset_y, offset_z))

result.val().exportStl('MCTS_with_Const.stl')
