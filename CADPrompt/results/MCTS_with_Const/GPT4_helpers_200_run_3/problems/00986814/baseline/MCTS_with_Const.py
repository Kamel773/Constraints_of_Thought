import cadquery as cq
# Base rectangle dimensions
length = 0.25
width = 0.75
height = 0.02
# Cylinder specs
dia = 0.07
rad = dia / 2
cyl_height = 0.04
# 1. Create the base rectangle
base = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))
# 2. Positioning for cylinders: both on one (short) end, next to each other
# Place both at one end (along -Y edge), centered along X, but shifted to be adjacent
# To keep them adjacent, their centers are separated by their diameter
# Place them near the -Y edge, offset so they don't overhang
edge_offset = rad + 0.01  # 0.01 units clearance from the edge
center_y = -width / 2 + edge_offset
# Center both cylinders along X, with spacing so they are next to each other
total_cyl_span = dia * 2
x1 = -dia / 2
x2 = dia / 2
# 3. Draw two circles on the top face and extrude
cylinders = (
    base.faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .pushPoints([(x1, center_y), (x2, center_y)])
    .circle(rad)
    .extrude(cyl_height)
)
result = cylinders
result.val().exportStl("MCTS_with_Const.stl")