import cadquery as cq
import math

# Dimensions
length = 0.46077
width = 0.75
height = 0.048077

# Angle between the two 'pages' (obtuse, e.g., 140 deg)
open_angle_deg = 140
open_angle_rad = math.radians(open_angle_deg)
half_angle_rad = open_angle_rad / 2

# Center to hinge (spine) offset
half_length = length / 2

# First rectangle (left 'page')
left = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))

# Second rectangle (right 'page'), start at origin, then rotate around spine edge
# The spine edge runs along Y axis at X=0
# To rotate around that edge:
# 1. Move rectangle so its edge is at X=0
# 2. Rotate around Y axis at X=0
# 3. Move it back to the origin (since rotation happens around X=0)

# Create the right 'page' at its local position
right = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))
# Move so its left edge is at X=0
right = right.translate((half_length, 0, 0))
# Rotate around Y axis (spine) by (180-open_angle_deg)
right = right.rotate((0,0,0), (0,1,0), 180-open_angle_deg)
# Move back so the shared edge is at X=0
right = right.translate((-half_length, 0, 0))

# Combine both halves
result = left.union(right)

result.val().exportStl("MCTS_with_CoT.stl")