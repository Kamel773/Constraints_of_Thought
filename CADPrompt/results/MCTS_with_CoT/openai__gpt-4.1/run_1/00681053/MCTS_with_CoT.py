import cadquery as cq
import math

# Book parameters
length = 0.46077
width = 0.75
thickness = 0.048077
open_angle_deg = 140  # obtuse angle between covers
open_angle_rad = math.radians(open_angle_deg)

# First rectangle (left cover)
cover1 = cq.Workplane("XY").box(length, width, thickness, centered=(False, True, False))

# Second rectangle (right cover), build in XY, then rotate and position
cover2 = cq.Workplane("XY").box(length, width, thickness, centered=(False, True, False))

# The shared 'spine' edge is along Y at X=0 for both covers
# Move cover2 so its 'spine' aligns with cover1, then rotate about the spine
# 1. Move cover2's origin to X=0 (already aligned)
# 2. Rotate cover2 about the 'spine' (Y axis at X=0), by (open_angle_deg-180) degrees
#    (since 180 would be flat, >180 would be 'closed', <180 is open)
#    To open the book, we rotate by (180 - open_angle_deg) degrees
cover2 = cover2.translate((0, 0, 0))
cover2 = cover2.rotate((0,0,0), (0,1,0), 180-open_angle_deg)

# Assemble the two covers
book = cover1.union(cover2)

book.val().exportStl("MCTS_with_CoT.stl")