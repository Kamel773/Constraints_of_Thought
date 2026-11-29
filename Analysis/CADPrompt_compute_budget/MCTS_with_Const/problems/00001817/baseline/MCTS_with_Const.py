import cadquery as cq
# Tabletop dimensions
length = 1.20302
width = 0.55872
top_thickness = 0.020134
# Leg dimensions
leg_size = 0.060403
leg_height = 0.75
# Create tabletop at the correct Z (top of legs)
result = cq.Workplane('XY').box(length, width, top_thickness)
# Calculate leg positions (measured from center to leg center)
x_offset = (length / 2) - (leg_size / 2)
y_offset = (width / 2) - (leg_size / 2)
leg_z = -(leg_height / 2) - (top_thickness / 2)
# Add four legs
for x_sign in [1, -1]:
    for y_sign in [1, -1]:
        leg_x = x_sign * x_offset
        leg_y = y_sign * y_offset
        result = result.union(
            cq.Workplane('XY').center(leg_x, leg_y).transformed(offset=(0,0,leg_z)).box(leg_size, leg_size, leg_height)
        )
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")