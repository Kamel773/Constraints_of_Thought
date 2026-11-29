import cadquery as cq
from cadquery import Workplane
import numpy as np
# I disagree with the UNVERIFIED: Position and orient the final object properly check
# Define the parameters
height = 0.691189
radius = 0.375 / 2
diameter = 0.375
cut_length = 0.208765
# Create a cylinder
cyl = Workplane("XY").circle(radius).extrude(height)
# Define the cutting plane points
p1 = (diameter/2, radius, 0)
p2 = (diameter/2, -radius, 0)
p3 = (diameter/2 - cut_length, radius, height)
p4 = (diameter/2 - cut_length, -radius, height)
# Create the cutting plane
cut_plane = Workplane("XY").moveTo(p1[0], p1[1]).lineTo(p2[0], p2[1]).lineTo(p4[0], p4[1]).lineTo(p3[0], p3[1]).close().extrude(-height, both=True)
# Slice the cylinder
result = cyl.cut(cut_plane)
# Export the result
result.val().exportStl("MCTS_with_Const.stl")