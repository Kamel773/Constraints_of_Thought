import cadquery as cq
import math

# Parameters
horizontal_length = 0.024896
spline_length = 0.752339
extrude_depth = 0.018672
vertical_straight_length = 0.05  # Reasonable straight extension after spline for completion

# Spline control points to create a gentle upward curve
# Start at (horizontal_length, 0)
# End point is chosen so total curve length is ~0.752339 units
# Use three control points for a simple curve

start = (0, 0)
horiz_end = (horizontal_length, 0)
spline_cp1 = (horizontal_length + 0.06, 0.10)
spline_cp2 = (horizontal_length + 0.01, 0.4)
spline_end = (horizontal_length + 0.0, 0.752339)

# After the spline, draw a straight vertical segment
vertical_end = (spline_end[0], spline_end[1] + vertical_straight_length)

# Build the sketch
result = (
    cq.Workplane("XY")
    .moveTo(*start)
    .lineTo(*horiz_end)
    .spline([spline_cp1, spline_cp2, spline_end])
    .lineTo(*vertical_end)
    .close()
    .extrude(extrude_depth)
)

result.val().exportStl("MCTS_with_CoT.stl")