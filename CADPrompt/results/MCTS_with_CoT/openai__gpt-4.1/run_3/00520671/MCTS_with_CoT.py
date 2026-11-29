import cadquery as cq

# Dimensions
base_dia = 1.5
base_h = 0.06
center_dia = 0.75
center_h = 0.375
rect_len = 0.21
rect_wid = 0.45
pad = 0.12

# Create base cylinder
result = cq.Workplane('XY').circle(base_dia / 2).extrude(base_h)

# Add central raised cylinder
result = result.union(
    cq.Workplane('XY').circle(center_dia / 2).extrude(center_h)
)

# Calculate rectangle cutout position (right side of central cylinder, with padding from edge)
# The rectangle's inner edge is pad away from the base cylinder's outer edge
# The outermost point of the rectangle along X is (base_dia / 2) - pad
# The rectangle is longer along X (length), shorter along Y (width)
rect_outer_x = (base_dia / 2) - pad
rect_center_x = rect_outer_x - (rect_len / 2)
rect_center_y = 0
rect_center_z = base_h / 2

# Cut rectangle through the base cylinder (ensure it cuts all the way)
result = result.cut(
    cq.Workplane('XY')
    .center(rect_center_x, rect_center_y)
    .rect(rect_len, rect_wid)
    .extrude(base_h * 2, both=True)
)

result.val().exportStl("MCTS_with_CoT.stl")