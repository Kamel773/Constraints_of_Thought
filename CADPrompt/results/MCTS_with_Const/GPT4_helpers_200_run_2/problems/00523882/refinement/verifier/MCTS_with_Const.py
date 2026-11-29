import cadquery as cq
import math
# First trapezoidal prism parameters
base1 = 1.11043
top1 = 0.55953
height1 = 0.625913
width1 = 1.0011
delta1 = (base1 - top1) / 2
# Vertices (trapezoid in XY, base at y=0)
points1 = [
    (0, 0),
    (base1, 0),
    (base1 - delta1, height1),
    (delta1, height1)
]
# Create first prism, extrude along Z (width)
prism1 = cq.Workplane('XY').polyline(points1).close().extrude(width1)
# Second trapezoidal prism parameters
base2 = 1.27908
top2 = 0.619642
height2 = 0.75
width2 = 0.201835
delta2 = (base2 - top2) / 2
points2 = [
    (0, 0),
    (base2, 0),
    (base2 - delta2, height2),
    (delta2, height2)
]
# The second prism will be attached to the back (Z=max) face of the first prism, centered horizontally.
# To do this, we want the base of the second prism to align with the base of the first prism along XY plane,
# and the second prism to be attached flush along Z at width1 (after extrude).
# Place base of prism2 at (-(base2-base1)/2, 0) so it's centered on first's base.
prism2_profile = cq.Workplane('XY').polyline(points2).close()
prism2 = (
    prism2_profile
    .extrude(width2)
    .translate((-(base2-base1)/2, 0, width1))
)
# Union the two solids
result = prism1.union(prism2)
result.val().exportStl('MCTS_with_Const.stl')
