import cadquery as cq

# Parameters
top_height = 0.204477
mid_length = 0.234841
mid_shift = 0.004644
bottom_length = 0.11742
bottom_shift = 0.002349
mid_height = 0.280088  # not directly used in the point positions
top_height = 0.204477
bottom_height = 0.279461
extrude_length = 0.75

# Compute point positions
# (0, top_height)
pt_top = (0, top_height)
# (-mid_length/2 + mid_shift, 0)
pt_mid_left = (-mid_length/2 + mid_shift, 0)
# (-bottom_length/2 + bottom_shift, -bottom_height)
pt_bot_left = (-bottom_length/2 + bottom_shift, -bottom_height)
# (bottom_length/2 + bottom_shift, -bottom_height)
pt_bot_right = (bottom_length/2 + bottom_shift, -bottom_height)
# (mid_length/2 + mid_shift, 0)
pt_mid_right = (mid_length/2 + mid_shift, 0)

points = [pt_top, pt_mid_left, pt_bot_left, pt_bot_right, pt_mid_right]

# Create the pentagonal prism
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(extrude_length)
)

# Align the prism so the bottom face is flat on the XY plane
# Since the sketch is already on the XY plane and extrusion is in +Z, this is already satisfied.
# But to ensure, we move the solid so its lowest Z is at 0 (in case of tiny floating point errors):
bb = result.val().BoundingBox()
if bb.zmin != 0:
    result = result.translate((0, 0, -bb.zmin))

# Export
result.val().exportStl("MCTS.stl")