import cadquery as cq

# Dimensions
length = 0.75
width = 0.340821
height = 0.031444
left_margin = 0.117823
right_margin = 0.16366
offset = 0.047166

# Calculate the 2D coordinates of the base trapezoid
# Place the base so its lower left is at (0,0) for simplicity
p1 = (left_margin, 0)
p2 = (length - right_margin, 0)
p3 = (length, width)
p4 = (0, width)
trapezoid_pts = [p1, p2, p3, p4]

# Create the outer trapezoid
result = cq.Workplane("XY").polyline(trapezoid_pts).close().extrude(height)

# Offset inward for the inner trapezoid
# Offset each edge inward by 'offset'
inner_p1 = (left_margin + offset, 0 + offset)
inner_p2 = (length - right_margin - offset, 0 + offset)
inner_p3 = (length - offset, width - offset)
inner_p4 = (0 + offset, width - offset)
inner_trapezoid_pts = [inner_p1, inner_p2, inner_p3, inner_p4]

# Cut the inner trapezoid
hole = cq.Workplane("XY").polyline(inner_trapezoid_pts).close().extrude(height + 1e-3)
result = result.cut(hole)

result.val().exportStl("MCTS_with_CoT.stl")