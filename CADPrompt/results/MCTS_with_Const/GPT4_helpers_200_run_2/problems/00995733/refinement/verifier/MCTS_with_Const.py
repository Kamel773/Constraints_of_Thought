import cadquery as cq
from math import cos, sin, radians

# Parameters
horiz_length = 0.024896  # Horizontal section length
curve_length = 0.752339  # Length along the spline (vertical section)
extrude_depth = 0.018672  # Extrusion depth
track_width = 0.018      # Thickness of the 'L' leg
curve_height = 0.22      # Bow height of the curve (outwards)
straight_vert_length = 0.10  # Length of straight vertical after curve

# The sketch will be built CCW, starting at the origin
# 1. Move right horizontally (short leg), then up the curved vertical,
# then up a straight vertical, then close the shape with thickness.

# Start points
p0 = (0, 0)  # Start at origin
p1 = (horiz_length, 0)  # End of horizontal section

# Create spline control points for the curved vertical section
# We want a smooth curve from p1, bowing out right, ending at curve_length above p1.
# We'll parameterize by t in [0,1], with t=0 at p1 and t=1 at end of curve.
curve_steps = 8  # More steps for smoother curve
spline_pts = []
for i in range(1, curve_steps + 1):
    t = i / curve_steps
    # x(t) starts at p1[0], bows right by curve_height
    x = p1[0] + curve_height * sin(radians(90 * t))
    # y(t) goes from 0 to curve_length
    y = p1[1] + curve_length * t
    spline_pts.append((x, y))

# End of spline
p2 = spline_pts[-1]
# End of straight vertical
p3 = (p2[0], p2[1] + straight_vert_length)

# Now build the outer profile (right side): p0 -> p1 -> spline_pts -> p3
outer_profile = [p0, p1] + spline_pts + [p3]

# Now, offset inwards by track_width to build the inner profile
# We'll do this by constructing the inner points in reverse:
# From p3, move left by track_width
p4 = (p3[0] - track_width, p3[1])
# Move down straight to match the bottom of the curve
p5 = (p2[0] - track_width, p2[1])
# For the curve, offset each spline_pt left by track_width, reversed
spline_pts_in = []
for pt in reversed(spline_pts):
    spline_pts_in.append((pt[0] - track_width, pt[1]))
# From p1, move left by track_width
p6 = (p1[0] - track_width, p1[1])
# Back to p0

# Inner profile: p4 -> p5 -> spline_pts_in -> p6 -> p0
inner_profile = [p4, p5] + spline_pts_in + [p6, p0]

# Build the wire
wp = cq.Workplane('XY')
sk = wp.moveTo(*p0)
sk = sk.lineTo(*p1)
sk = sk.spline(spline_pts)
sk = sk.lineTo(*p3)
sk = sk.lineTo(*p4)
sk = sk.lineTo(*p5)
sk = sk.spline(spline_pts_in)
sk = sk.lineTo(*p6)
sk = sk.close()

# Extrude to create solid
result = sk.extrude(extrude_depth)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
