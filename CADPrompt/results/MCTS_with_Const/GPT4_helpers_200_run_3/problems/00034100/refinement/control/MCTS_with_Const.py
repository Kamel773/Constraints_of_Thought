import cadquery as cq

# Dimensions
length = 0.47368
width = 0.31579
height = 0.75
hole_dia = 0.196206
hole_top_offset = 0.146132
slit_width = 0.007895
slit_depth = 0.196132

# Create the rectangular block
result = cq.Workplane("XY").box(length, width, height)

# Calculate Z positions
block_top_z = height / 2
block_bot_z = -height / 2
# The hole axis should start at (block_top_z - hole_top_offset), and go downward through block
hole_axis_start_z = block_top_z - hole_top_offset
hole_depth = height  # Deep enough to guarantee through-hole

# Cut the hole: position workplane at the correct depth below the top face
result = (
    result
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(0, 0, -hole_top_offset))
    .hole(hole_dia, hole_depth)
)

# Slit: from top of hole to the nearer short edge, through top to depth slit_depth
# The slit extends from the tangent of the hole to the nearest rectangle edge along Y
# Center of slit is at (0, y_c), where y_c = (width/2) - (slit_length/2)
# But slit starts at (0, hole radius) and ends at (0, width/2)
slit_start_y = hole_dia / 2
slit_end_y = width / 2
slit_length = slit_end_y - slit_start_y
slit_center_y = (slit_start_y + slit_end_y) / 2

slit_profile = (
    cq.Workplane("XY")
    .center(0, slit_center_y)
    .rect(slit_width, slit_length)
)

# Position the workplane at the top surface
result = (
    result
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .cut(slit_profile.extrude(-slit_depth))
)

result.val().exportStl("MCTS_with_Const.stl")
