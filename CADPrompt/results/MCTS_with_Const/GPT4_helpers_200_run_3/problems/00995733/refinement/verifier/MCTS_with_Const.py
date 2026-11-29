import cadquery as cq

# Parameters
horiz_len = 0.024896
vert_curved_len = 0.752339
extrude_depth = 0.018672
section_width = 0.015

# Define spline points for outer vertical (curved) section
spline_outer = [
    (horiz_len + 0.01, 0.07),
    (horiz_len + 0.008, 0.18),
    (horiz_len - 0.004, 0.38),
    (horiz_len - 0.010, 0.6),
    (horiz_len, vert_curved_len)
]

# Define spline points for inner vertical (curved) section, offset horizontally by section_width
spline_inner = [
    (horiz_len - section_width - 0.005, 0.08),
    (horiz_len - section_width - 0.008, 0.18),
    (horiz_len - section_width + 0.004, 0.38),
    (horiz_len - section_width + 0.010, 0.6),
    (0, 0)
]

sk = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(horiz_len, 0)
    .spline(spline_outer)
    .lineTo(horiz_len - section_width, vert_curved_len + 0.07)
    .lineTo(horiz_len - section_width, 0.09)
    .spline(spline_inner, includeCurrent=True)
    .close()
)

result = sk.extrude(extrude_depth)
result.val().exportStl("MCTS_with_Const.stl")
