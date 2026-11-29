import cadquery as cq

# Base rectangle dimensions
base_length = 0.9375
base_width = 1.5
base_height = 0.375

# L-shape arm dimensions
l_arm1_length = 0.234375  # short arm (along length)
l_arm1_height = 0.328125
l_arm2_length = base_length  # long arm uses base length
l_thickness = 0.234375  # thickness of the L arms
l_extrude = 0.234375  # thickness of the L block (extruded vertically)

# Create the base block, centered on XY
base = cq.Workplane("XY").box(base_length, base_width, base_height)

# Create the 2D L-shape profile
# Start at (0,0), draw short arm up, then across, then long arm down, then back
l_points = [
    (0, 0),
    (0, l_arm1_height),
    (l_arm1_length, l_arm1_height),
    (l_arm1_length, l_thickness),
    (l_arm2_length, l_thickness),
    (l_arm2_length, 0),
    (0, 0)
]

# Place the L so that its (0,0) corner aligns with the top front left of the base block
# Calculate the X,Y position of the top front left corner of the base:
base_min_x = -base_length / 2
base_max_y = base_width / 2

# The L-shape is sketched in the XY plane at Z = base_height/2 (top of base)
l_shape = (
    cq.Workplane("XY")
    .workplane(offset=base_height/2)
    .transformed(offset=(base_min_x, base_max_y, 0))
    .polyline(l_points)
    .close()
    .extrude(l_extrude)
)

# Combine the base and L block
result = base.union(l_shape)

# Center the object vertically by shifting down by half the base height
result = result.translate((0, 0, -base_height/2))

result.val().exportStl("MCTS_with_Const.stl")