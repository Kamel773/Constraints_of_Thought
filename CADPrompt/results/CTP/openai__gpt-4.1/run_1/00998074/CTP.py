import cadquery as cq

# Parameters
circle_d = 0.358436
circle_r = circle_d / 2
rect_w = 0.592709
rect_l = 0.192347  # Not used
rect_h = 7 * rect_w
rect_overlap = 0.02193
hole_d = 0.052367
hole_r = hole_d / 2
hole_offset = 0.048552
extrude_depth = 0.029536

# Placement calculations
rect_bottom_y = circle_r - rect_overlap
rect_center_y = rect_bottom_y + rect_h / 2
rect_top_y = rect_bottom_y + rect_h
hole_center_y = rect_top_y - hole_offset

# Create 2D profile: circle at origin
profile = cq.Workplane('XY').circle(circle_r)

# Add rectangle above circle, at correct y offset
profile = profile.union(
    cq.Workplane('XY').rect(rect_w, rect_h).translate((0, rect_center_y))
)

# Extrude the profile
result = profile.extrude(extrude_depth)

# Cut the hole, at correct y offset
result = result.cut(
    cq.Workplane('XY').circle(hole_r).translate((0, hole_center_y)).extrude(extrude_depth + 1e-3)
)

# Export STL
result.val().exportStl('CTP.stl')