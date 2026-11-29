import cadquery as cq

# Dimensions
length = 0.75
width = 0.340821
height = 0.031444
left_margin = 0.117823
right_margin = 0.16366
hole_offset = 0.047166

# Calculate the coordinates of the outer trapezoid
# Trapezoid aligned along X (length), Y (width)
# Bottom base (y = -width/2):
#   Left:  (-length/2 + left_margin, -width/2)
#   Right: (length/2 - right_margin, -width/2)
# Top base (y = width/2):
#   Left:  (-length/2, width/2)
#   Right: (length/2, width/2)

outer_pts = [
    (-length/2 + left_margin, -width/2),
    (length/2 - right_margin, -width/2),
    (length/2, width/2),
    (-length/2, width/2)
]

# Create outer trapezoid
result = cq.Workplane("XY").polyline(outer_pts).close().extrude(height)

# Calculate the coordinates of the inner (hole) trapezoid
# Offset each edge inward by hole_offset
# For parallel edges, move both bases inward by hole_offset in Y
# For the slanted sides, move in by hole_offset along X at each base
inner_pts = [
    (outer_pts[0][0] + hole_offset, outer_pts[0][1] + hole_offset),  # Bottom left
    (outer_pts[1][0] - hole_offset, outer_pts[1][1] + hole_offset),  # Bottom right
    (outer_pts[2][0] - hole_offset, outer_pts[2][1] - hole_offset),  # Top right
    (outer_pts[3][0] + hole_offset, outer_pts[3][1] - hole_offset)   # Top left
]

# Cut the inner trapezoidal hole
result = result.faces('>Z').workplane().polyline(inner_pts).close().cutBlind(-height)

# Export as STL
result.val().exportStl("MCTS_with_CoT.stl")