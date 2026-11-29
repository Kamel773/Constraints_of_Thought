import cadquery as cq

# Dimensions
length = 1.5
width = 0.016304
height = 1.22283
hole_dia = 0.130435
hole_spacing = 0.195652
hole_count = 3
hole_x_from_left = 0.433378

# Calculate hole positions
# Place box so center is at (0,0,0)
# The left edge x = -length/2; so hole x = left edge + offset
hole_x = -length/2 + hole_x_from_left
# The holes are aligned along Z (height), centered on width (Y=0)
hole_z_start = -height/2 + (hole_dia/2)  # First hole's center
holes_zc = [hole_z_start + i*hole_spacing for i in range(hole_count)]

# Create main box
result = cq.Workplane('XY').box(length, width, height)

# Drill through holes (through height of box)
# Each hole at (hole_x, 0, zc), through the width (Y axis)
for zc in holes_zc:
    result = result.faces('>Y').workplane(origin=(hole_x, 0, zc)).hole(hole_dia, depth=width, clean=True)

result.val().exportStl("MCTS_with_Const.stl")
