import cadquery as cq
import math

# Parameters
horiz_len = 0.024896
vert_curved_len = 0.752339
extrude_depth = 0.018672
section_width = 0.015  # width/thickness of the 'L' leg
curve_radius = 0.04   # radius for the curve of the vertical section

# Start sketch on XY plane
sk = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(horiz_len, 0)  # Horizontal section
    # Spline for curved vertical section
    .spline([
        (horiz_len + 0.01, 0.07),
        (horiz_len + 0.008, 0.18),
        (horiz_len - 0.004, 0.38),
        (horiz_len - 0.010, 0.6),
        (horiz_len, vert_curved_len)
    ])
    .lineTo(horiz_len - section_width, vert_curved_len + 0.07)  # Straight segment after curve
    .lineTo(horiz_len - section_width, 0.09)  # Down straight, parallel to previous spline
    # Mirror spline points for inside of L, but offset by section_width
    .spline([
        (horiz_len - section_width - 0.005, 0.08),
        (horiz_len - section_width - 0.008, 0.18),
        (horiz_len - section_width + 0.004, 0.38),
        (horiz_len - section_width + 0.010, 0.6),
        (0, 0)
    ], includeCurrent=True)
    .close()
)

result = sk.extrude(extrude_depth)
result.val().exportStl("MCTS_with_Const.stl")
