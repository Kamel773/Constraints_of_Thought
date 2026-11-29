import cadquery as cq

# Parameters
base_length = 0.75
height = 0.340821
left_margin = 0.117823
right_margin = 0.16366
extrude_height = 0.031444
offset = 0.047166

# Calculate top width of outer trapezoid
outer_top_width = base_length - left_margin - right_margin

# Outer trapezoid points (drawn CCW starting at bottom left)
p0 = (0, 0)
p1 = (base_length, 0)
p2 = (base_length - right_margin, height)
p3 = (left_margin, height)
outer_pts = [p0, p1, p2, p3]

# Create main body
result = (
    cq.Workplane("XY")
    .polyline(outer_pts)
    .close()
    .extrude(extrude_height)
)

# Now create the inner trapezoid profile by offsetting inward
# Calculate new margins and offsets
inner_left_margin = left_margin + offset
inner_right_margin = right_margin + offset
inner_base_length = base_length - 2 * offset
inner_height = height - 2 * offset
inner_top_width = inner_base_length - inner_left_margin - inner_right_margin

# Inner trapezoid points (drawn CCW starting at bottom left)
ip0 = (offset, offset)
ip1 = (offset + inner_base_length, offset)
ip2 = (offset + inner_base_length - inner_right_margin, offset + inner_height)
ip3 = (offset + inner_left_margin, offset + inner_height)
inner_pts = [ip0, ip1, ip2, ip3]

# Cut the inner trapezoid
result = (
    result.faces("<Z")
    .workplane()
    .polyline(inner_pts)
    .close()
    .cutThruAll()
)

result.val().exportStl("MCTS_with_Const.stl")