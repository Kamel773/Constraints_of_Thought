import cadquery as cq
# Dimensions (in meters)
vert_length = 0.036
vert_width = 0.0135
vert_height = 0.9
horiz_length = 0.24
horiz_width = 0.0135
horiz_thickness = 0.036
# Main vertical rectangle (vertical stem)
vertical = cq.Workplane("XY").box(vert_length, vert_width, vert_height, centered=(True, True, False))
# Positioning for horizontal arm
# The top of the vertical is at Z = vert_height (since bottom at Z=0)
# The top of the horizontal arm should be 0.15m below the top of the vertical, so Z = vert_height - 0.15
# The horizontal arm is extruded along X (thickness), so we want it to bisect the vertical stem
# Place the center of the horizontal arm accordingly
horiz_z = vert_height - 0.15 - (horiz_thickness / 2)  # Center Z of horizontal arm
# The horizontal arm should be centered along the Y axis, and along X as well
horizontal = (
    cq.Workplane("XY")
    .center(0, 0)
    .transformed(offset=(0, 0, horiz_z))
    .box(horiz_thickness, horiz_length, horiz_width, centered=(True, False, True))
)
# Rotate the horizontal arm to be perpendicular to the stem (so it's along Y, not along X)
horizontal = horizontal.rotate((0, 0, 0), (0, 0, 1), 90)
# Union the two parts
t_shape = vertical.union(horizontal)
result = t_shape
result.val().exportStl("MCTS_with_Const.stl")