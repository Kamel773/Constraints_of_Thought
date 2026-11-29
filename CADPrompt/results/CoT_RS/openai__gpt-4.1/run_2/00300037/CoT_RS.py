import cadquery as cq

# Dimensions
u_length = 0.75
u_width = 0.199115
extrude_height = 0.165929
leg_width = 0.126106
leg_height = 0.225664
u_thickness = u_width  # U thickness for the legs
leg_offset = 0.02  # Small overlap value for the squares

# Create U-shaped profile
u_outer = cq.Workplane('XY').rect(u_length, u_width).extrude(extrude_height)
u_inner = cq.Workplane('XY').rect(u_length - 2 * u_thickness, u_width - u_thickness).extrude(extrude_height)

# Ensure inner rectangle dimensions are positive
if (u_length - 2 * u_thickness > 0) and (u_width - u_thickness > 0):
    u_shape = u_outer.cut(u_inner)
else:
    u_shape = u_outer

# Calculate corner positions for squares
# Bottom left corner of U
bl_x = -u_length / 2 + leg_width / 2 - leg_offset
bl_y = -u_width / 2 + leg_height / 2 - leg_offset
# Bottom right corner of U
br_x = u_length / 2 - leg_width / 2 + leg_offset
br_y = -u_width / 2 + leg_height / 2 - leg_offset

# Left square
left_square = (cq.Workplane('XY')
    .center(bl_x, bl_y)
    .rect(leg_width, leg_height)
    .extrude(extrude_height)
)

# Right square
right_square = (cq.Workplane('XY')
    .center(br_x, br_y)
    .rect(leg_width, leg_height)
    .extrude(extrude_height)
)

# Combine all parts
result = u_shape.union(left_square).union(right_square)

# Export as STL
cq.exporters.export(result, "CoT_RS.stl")
