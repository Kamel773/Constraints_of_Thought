import cadquery as cq
import math

# Dimensions
length = 0.46077
width = 0.75
thickness = 0.048077
open_angle_deg = 120  # obtuse angle for open book
half_angle = (open_angle_deg - 180) / 2  # angle offset from flat (negative)

# First rectangle (left cover)
left_cover = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(thickness)
)

# Second rectangle (right cover), positioned to share the long edge and opened by open_angle_deg
# The shared edge is along Y=width/2 for left, and Y=width/2 for right, both at Z=0
# We'll rotate the right cover around the shared edge by -half_angle degrees (open)

# Create right cover at origin
right_cover = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(thickness)
)

# Move right cover so its long edge coincides with left cover's right edge
# The shared edge is at X=length/2
right_cover = (
    right_cover
    .translate((length, 0, 0))
)

# Rotate right cover around the shared spine edge
# The shared edge goes from (length/2, -width/2, 0) to (length/2, width/2, 0)
# So, move so the rotation axis is at X=length/2, then rotate, then move back
rotation_axis = (length, 0, 0)
right_cover = (
    right_cover
    .translate((-length/2, 0, 0))
    .rotate((length/2, 0, 0), (length/2, 1, 0), open_angle_deg - 180)
    .translate((length/2, 0, 0))
)

# Combine both covers
book = left_cover.union(right_cover)

book.val().exportStl("MCTS_with_CoT.stl")