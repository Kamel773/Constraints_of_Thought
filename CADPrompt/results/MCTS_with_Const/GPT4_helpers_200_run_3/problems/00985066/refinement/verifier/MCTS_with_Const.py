import cadquery as cq

# Dimensions in meters
upright_length = 0.05        # Depth (Y) of upright columns
upright_width = 0.35         # Width (X) of upright columns
upright_height = 0.725       # Height (Z) of upright columns
horiz_length = 1.175         # Length (X) of horizontal section
horiz_width = 0.35           # Depth (Y) of horizontal section
horiz_height = 0.025         # Height (Z) of horizontal section

# Derived values
half_horiz_len = horiz_length / 2
half_horiz_wid = horiz_width / 2
half_upright_wid = upright_width / 2
half_upright_len = upright_length / 2

# The uprights are at the ends, wider than the horizontal section
# The profile is built in the XY plane, then extruded in Z
# The geometry is symmetric about the Y axis (centered at X=0)

# Calculate the X offset between the center of the horizontal and the outer edges of the uprights
upright_x_offset = (upright_width - horiz_width) / 2

# Define the 2D profile points (XY), starting at bottom left of left upright and moving counterclockwise
p0 = (-half_horiz_len - upright_x_offset, -half_upright_len)
p1 = (p0[0], half_upright_len)
p2 = (p0[0] + upright_width, half_upright_len)
p3 = (p2[0], -half_upright_len)
p4 = (-half_horiz_len + half_horiz_wid, -half_upright_len)
p5 = (-half_horiz_len + half_horiz_wid, -half_horiz_wid)
p6 = (half_horiz_len - half_horiz_wid, -half_horiz_wid)
p7 = (half_horiz_len - half_horiz_wid, -half_upright_len)
p8 = (half_horiz_len + upright_x_offset, -half_upright_len)
p9 = (p8[0], half_upright_len)
p10 = (p8[0] - upright_width, half_upright_len)
p11 = (p10[0], -half_upright_len)
profile = [p0, p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11]

# Create the upright columns as a single extruded profile (upright_height - horiz_height)
wp = cq.Workplane("XY").polyline(profile).close()
solid = wp.extrude(upright_height - horiz_height)

# Create the horizontal section (top), placed on top of uprights
horizontal_start_z = upright_height - horiz_height
horizontal = (
    cq.Workplane("XY")
    .rect(horiz_length, horiz_width)
    .translate((0, 0, horizontal_start_z))
    .extrude(horiz_height)
)

# Union both parts
result = solid.union(horizontal)

# Export the STL
result.val().exportStl("MCTS_with_Const.stl")
