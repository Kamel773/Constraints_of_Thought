import cadquery as cq
import math

length = 0.46077
width = 0.75
height = 0.048077
angle_deg = 140  # obtuse angle between the 'pages'
angle_rad = math.radians(angle_deg)

# First page, positioned at origin
first_page = cq.Workplane("XY").rect(length, width).extrude(height)

# The spine is along y = width/2, x in [-length/2, length/2], z = 0
# Second page: create at origin, then rotate about the spine edge (x-axis at y=width/2, z=0)
# The rotation must be (180 - angle_deg) to create the obtuse angle between the two pages

# Build second page at origin
second_page = cq.Workplane("XY").rect(length, width).extrude(height)

# Move so the spine edge is at y=width/2
second_page = second_page.translate((0, width/2, 0))

# Rotate around spine edge (X axis at y=width/2, z=0)
second_page = second_page.rotate((0, width/2, 0), (1, 0, 0), 180-angle_deg)

# Move back so the spine edge is at y=0
second_page = second_page.translate((0, -width/2, 0))

# Union the two pages
result = first_page.union(second_page)

result.val().exportStl("MCTS_with_Const.stl")
