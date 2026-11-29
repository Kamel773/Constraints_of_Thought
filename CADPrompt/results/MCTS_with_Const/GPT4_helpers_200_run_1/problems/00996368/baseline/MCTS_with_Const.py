import cadquery as cq
import math

# Dimensions
rect_w = 0.399631
rect_h = 0.091591
extrude_h = 0.133054
semihex_len = rect_w * 2 / 3  # 0.266421
semihex_w = 0.188808

# Rectangle lower left at (0,0), longer edge along X
# Semi-hex goes on bottom edge, starting at (0,0)
# The semi-hexagon is a half-hexagon (3 segments, 2 vertices + ends)
# Construct profile points
points = []

# Rectangle: starting at (0,0) bottom left
p0 = (0, 0)
p1 = (rect_w, 0)
p2 = (rect_w, rect_h)
p3 = (0, rect_h)

# Semi-hex: base from (0,0) to (semihex_len,0), 3 segments
# The semi-hex apexes: divide base into 2 parts, so 3 vertices (including ends)
# For half-hexagon, the base is split into two segments, and the 3 outer points are:
# (0,0), (semihex_len/2, semihex_w), (semihex_len,0)

sh_p0 = (0, 0)
sh_p1 = (semihex_len/2, semihex_w)
sh_p2 = (semihex_len, 0)

# Build the profile:
sketch = (
    cq.Workplane("XY")
    .moveTo(*sh_p0)
    .lineTo(*sh_p1)
    .lineTo(*sh_p2)
    .lineTo(*p1) # (rect_w, 0)
    .lineTo(*p2) # (rect_w, rect_h)
    .lineTo(*p3) # (0, rect_h)
    .close()
)

result = sketch.extrude(extrude_h)
result.val().exportStl("MCTS_with_Const.stl")
