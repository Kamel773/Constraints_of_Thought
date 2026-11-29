import cadquery as cq

# Parameters
enable_inner_cutout = True
length = 0.75
width = 0.340821
height = 0.031444
left_margin = 0.117823
right_margin = 0.16366
offset = 0.047166

# Outer trapezoid
bottom_left = (left_margin, 0)
bottom_right = (length - right_margin, 0)
top_right = (length - right_margin - offset, width)
top_left = (left_margin + offset, width)
outer_pts = [bottom_left, bottom_right, top_right, top_left]

# Build the outer shape
result = cq.Workplane('XY').polyline(outer_pts).close().extrude(height)

if enable_inner_cutout:
    # Inner cutout - offset everything inward by 'offset'
    inner_bottom_left = (left_margin + offset, offset)
    inner_bottom_right = (length - right_margin - offset, offset)
    inner_top_right = (length - right_margin - offset, width - offset)
    inner_top_left = (left_margin + offset, width - offset)
    inner_pts = [inner_bottom_left, inner_bottom_right, inner_top_right, inner_top_left]
    # Position the inner sketch at the top face (Z = height)
    result = result.faces('>Z').workplane().polyline(inner_pts).close().cutBlind(-height)

# Export
result.val().exportStl('CoV.stl')