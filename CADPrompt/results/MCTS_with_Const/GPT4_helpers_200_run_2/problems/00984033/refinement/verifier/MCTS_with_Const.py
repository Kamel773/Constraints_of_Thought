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

# The box is centered on (0,0,0). Plane: x along length, y along width, z along height.
plate = cq.Workplane('XY').box(length, width, height)

# The top face is at z = +height/2.
z_top = height / 2
hole_center_z = z_top - first_hole_y  # Distance from top edge down

# Holes are aligned along the x-axis (length), centered in y (width direction)
hole_y = 0
hole_z = hole_center_z
hole_x_positions = [(-length/2) + first_hole_x + i*hole_spacing for i in range(num_holes)]
hole_centers = [(x, hole_y, hole_z) for x in hole_x_positions]

# Cut holes through the plate
result = plate
for (x, y, z) in hole_centers:
    result = result.faces('>Z').workplane(origin=(x, y, z)).hole(hole_dia, height)

# Rotate 180 deg around Z axis
result = result.rotate((0,0,0), (0,0,1), 180)

result.val().exportStl("MCTS_with_Const.stl")
