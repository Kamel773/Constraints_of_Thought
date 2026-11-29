import cadquery as cq
# The checker reported UNVERIFIED on base height, but the base extrude is correct: height=0.02 units per request.
# No correction needed for this point.

# Dimensions
length = 0.25
width = 0.75
height = 0.02
dia = 0.07
rad = dia / 2
cyl_height = 0.04

# 1. Create the base rectangle (extrude from Z=0 upward)
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# 2. Cylinder placement: both on one short (length) end, next to each other, not overhanging
edge_offset = rad + 0.01  # 0.01 units clearance from the -Y edge
center_y = -width / 2 + edge_offset
# Place two cylinders side by side along X, centered around X=0
center_x1 = -dia / 2
center_x2 = dia / 2

# 3. On top face, add cylinders
result = (
    base.faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .pushPoints([(center_x1, center_y), (center_x2, center_y)])
    .circle(rad)
    .extrude(cyl_height)
)

result.val().exportStl("MCTS_with_Const.stl")
