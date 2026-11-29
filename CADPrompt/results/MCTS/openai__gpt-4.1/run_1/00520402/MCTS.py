import cadquery as cq
import math

# Dimensions
outer_diameter = 0.078575
inner_diameter = 0.058318
cyl_height = 0.75
semi_cut_diameter = 0.078654

# 1. Create hollow cylinder
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(cyl_height)
)

# 2. Select the cylindrical outer side face (should be only one cylindrical face)
# The correct selector for the cylindrical side face is: '|Z'
side_face = result.faces("|Z")
# Make sure to select only the side (cylindrical) face
side_face = side_face.val()

# 3. Sketch semi-circular profile on mid-height, tangent to outer side
wp = cq.Workplane(obj=side_face).workplane(centerOption="CenterOfBoundBox")
# The origin is at the center of the side face, at mid-height

# Draw a semi-circle arc starting at (-r, 0), ending at (r, 0), center at (0, 0), arc goes up 180 deg
r = semi_cut_diameter / 2
wp = wp.moveTo(-r, 0)
wp = wp.threePointArc((0, r), (r, 0)).close()

# 4. Cut through with extrude
cut_length = outer_diameter  # long enough to fully cut through
result = result.cut(wp.extrude(-cut_length, both=True))

# 5. Export STL
result.val().exportStl("MCTS.stl")