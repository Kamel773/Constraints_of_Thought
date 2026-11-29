import cadquery as cq

# Dimensions as per request
horiz_len = 0.024896
vert_total_len = 0.752339
extrude_depth = 0.018672
thickness = 0.03
curve_height = 0.15
curve_radius = 0.09

# Horizontal section (bottom of L)
p0 = (0, 0)
p1 = (horiz_len, 0)

# Spline curve for the lower part of the vertical section
# The spline starts at the end of the horizontal segment and ends at the base of the main vertical
# We'll use a smooth S-curve upwards to curve_height
spline_pts = [
    (horiz_len, curve_height * 0.5),
    (horiz_len - curve_radius * 0.5, curve_height),
    (horiz_len - curve_radius, curve_height)
]

# Main vertical section (straight up)
p2 = (horiz_len - curve_radius, curve_height)
p3 = (horiz_len - curve_radius, vert_total_len)
p4 = (horiz_len - curve_radius - thickness, vert_total_len)

# Return along thickness to the left
p5 = (horiz_len - curve_radius - thickness, curve_height)

# Lower horizontal closure
# Connect back with a line and spline mirroring the first spline
# For the bottom, we make the thickness equal to the rest of the profile
p6 = (thickness, curve_height)
p7 = (thickness, 0)

# Build the profile
w = cq.Workplane("XY")
w = w.moveTo(*p0)
w = w.lineTo(*p1)
w = w.spline(spline_pts)
w = w.lineTo(*p3)
w = w.lineTo(*p4)
w = w.lineTo(*p5)
w = w.spline([p6, p7], includeCurrent=True)
w = w.close()

result = w.extrude(extrude_depth)

result.val().exportStl("MCTS_with_Const.stl")
