import cadquery as cq
# Table top dimensions
length = 1.20302
width = 0.55872
top_thickness = 0.020134
# Leg dimensions
leg_side = 0.060403
leg_height = 0.75
# Create table top centered at origin
result = cq.Workplane('XY').box(length, width, top_thickness)
# Calculate offsets to position legs at corners, flush with table top edges
x_offset = (length - leg_side) / 2
y_offset = (width - leg_side) / 2
z_top_bottom = -top_thickness / 2  # Table top bottom face Z
leg_z = z_top_bottom - leg_height / 2  # Center of leg
# Define corner signs for placement
corners = [
    (+x_offset, +y_offset),
    (-x_offset, +y_offset),
    (-x_offset, -y_offset),
    (+x_offset, -y_offset)
]
for x, y in corners:
    leg = cq.Workplane('XY').box(leg_side, leg_side, leg_height)
    leg = leg.translate((x, y, leg_z))
    result = result.union(leg)
result.val().exportStl("MCTS_with_CoT.stl")