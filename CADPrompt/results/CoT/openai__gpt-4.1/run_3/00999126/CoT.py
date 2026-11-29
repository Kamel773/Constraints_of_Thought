import cadquery as cq

# Dimensions
total_length = 1.48234  # X (length)
total_width = 0.413495  # Y (width)
total_height = 0.039009  # Z (height)

# Right cutout
r_cutout_length = 0.147465
r_cutout_width = 0.183609
r_cutout_offset = 0.115044  # from right edge

# Left cutout
l_cutout_length = 0.320737
l_cutout_width = 0.187173
l_cutout_offset = 0.101171  # from left edge

# Base plate (extruded solid, centered on XY)
base = cq.Workplane("XY").rect(total_length, total_width).extrude(total_height)

# Right cutout position (distance from right edge, relative to center)
x_r_cutout = (total_length / 2) - r_cutout_offset - (r_cutout_length / 2)
# Left cutout position (distance from left edge, relative to center)
x_l_cutout = (-total_length / 2) + l_cutout_offset + (l_cutout_length / 2)

y_cutout = 0  # both cutouts are centered vertically

# Make right cutout solid
right_cutout = (
    cq.Workplane("XY")
    .center(x_r_cutout, y_cutout)
    .rect(r_cutout_length, r_cutout_width)
    .extrude(total_height + 0.01)
)

# Make left cutout solid
left_cutout = (
    cq.Workplane("XY")
    .center(x_l_cutout, y_cutout)
    .rect(l_cutout_length, l_cutout_width)
    .extrude(total_height + 0.01)
)

# Subtract cutouts from base
result = base.cut(right_cutout).cut(left_cutout)

# Translate along X by 0.008832 units and Z by half the height
result = result.translate((0.008832, 0, total_height / 2))

# Export to STL
result.val().exportStl("CoT.stl")
