import cadquery as cq

# Trapezoid outer dimensions
length = 0.75  # along X
width = 0.340821  # total width along Y
height = 0.031444  # extrusion height
right_margin = 0.16366  # distance from right edge to short base
left_margin = 0.117823  # distance from left edge to short base

# Calculate Y coordinates of corners
# Rectangle starts at (0,0), extends to (length, width)
# Trapezoid corners (clockwise from bottom-left):
#   Bottom left: (0, 0)
#   Bottom right: (length, 0)
#   Top right: (length - right_margin, width)
#   Top left: (left_margin, width)
outer_pts = [
    (0, 0),
    (length, 0),
    (length - right_margin, width),
    (left_margin, width)
]

# Offset for inner trapezoidal hole
offset = 0.047166

# Calculate inner (hole) trapezoid points by offsetting all edges inward
# The top and bottom are offset by 'offset' in Y
top_y = width - offset
bottom_y = offset
# The left and right X positions are offset by 'offset'
left_x = 0 + offset
right_x = length - offset
# The margins are reduced by 'offset'
inner_left_margin = left_margin + offset
inner_right_margin = right_margin + offset

inner_pts = [
    (left_x, bottom_y),
    (right_x, bottom_y),
    (right_x - inner_right_margin, top_y),
    (left_x + inner_left_margin, top_y)
]

# Create the outer trapezoid
result = (
    cq.Workplane("XY")
    .polyline(outer_pts)
    .close()
    .extrude(height)
)

# Create the inner trapezoid and cut it as a through hole
result = (
    result.faces('>Z')
    .workplane()
    .polyline(inner_pts)
    .close()
    .cutBlind(-height)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")