import cadquery as cq
import math

length = 0.46077
width = 0.75
height = 0.048077
angle_deg = 140  # Obtuse angle for open book (between the 'pages')
angle_rad = math.radians(angle_deg)

# First 'page' (rectangle)
first_page = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate the rotation and translation for the second page
# The shared edge is along the back (spine), at y = width / 2
# After extrusion, rotate the second page about the shared long edge (the 'spine')

# After rotation, translate so the long edge aligns with the first
# The rotation is around the X axis (long edge), at y = width/2, z = 0

# Second 'page' (rectangle), built at origin, then moved
second_page = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Move the second page: first to the spine position, then rotate around the spine
second_page = (
    second_page
    .translate((0, width/2, 0))
    .rotate((0, width/2, 0), (1, 0, 0), 180 - angle_deg)
    .translate((0, -width/2, 0))  # brings bottom edge back to y=0
)

# Move the second page so its spine edge connects to the first
second_page = second_page.translate((0, width, 0))

# Union the two pages
result = first_page.union(second_page)

result.val().exportStl("MCTS_with_Const.stl")
