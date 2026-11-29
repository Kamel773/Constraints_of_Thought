import cadquery as cq

# Plate dimensions
length = 1.16102
width = 0.0729
height = 1.5

# Hole parameters
hole_dia = 0.072899
# Distances from edges
left_dist = 0.252909
right_dist = 0.127776
from_top = 0.595655

# The rectangle is centered at (0,0), so center offsets:
half_length = length / 2
half_width = width / 2

# Y position of holes (from top edge)
hole_y = half_width - from_top

# X positions of holes
left_hole_x = -half_length + left_dist
right_hole_x = half_length - right_dist

# Create plate
plate = cq.Workplane("XY").rect(length, width).extrude(height)

# Cut two holes
result = plate.faces("+Z").workplane().pushPoints([
    (left_hole_x, hole_y),
    (right_hole_x, hole_y)
]).hole(hole_dia)

result.val().exportStl("MCTS_with_CoT.stl")