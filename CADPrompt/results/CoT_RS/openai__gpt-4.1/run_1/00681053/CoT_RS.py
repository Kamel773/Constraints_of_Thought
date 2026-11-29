import cadquery as cq
import math

# Parameters
length = 0.46077      # Length of each 'page'
width = 0.75          # Width of each 'page'
height = 0.048077     # Thickness of each 'page'
angle_deg = 140       # Angle between the two 'pages' (obtuse, like an open book)
angle_rad = math.radians(angle_deg)

# The 'spine' (hinge) will be at x = 0, so we'll build the left and right 'pages' from this edge

# Left page (lies in the x>0 half space, no rotation)
left_page = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(False, True, False))
)

# Right page (rotated about the spine)
# The rotation is around the y-axis at x=0
# To rotate about x=0:
#   1. Move so the edge is at the origin
#   2. Rotate
#   3. Move back
right_page = (
    cq.Workplane("XY")
    .transformed(offset=(0, 0, 0))
    .box(length, width, height, centered=(False, True, False))
    .translate((0, 0, 0))
    .rotate((0,0,0), (0,1,0), 180-angle_deg)  # angle between pages is angle_deg
)

# Move right page so its spine aligns with left page
# The right page is rotated about the y-axis at x=0, so we need to move it so that its 'spine' edge sits at x=0
# After rotation, the other corner is at:
x_offset = length * math.cos(angle_rad)
z_offset = length * math.sin(angle_rad)
right_page = right_page.translate((0, 0, 0)).translate((0, 0, 0))
# We need to move the rotated page so that its edge is at (0,0,0):
# Let's instead build the right page at x=0 and rotate it in place.
right_page = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(False, True, False))
    .rotate((0,0,0), (0,1,0), -(180-angle_deg))
)

# Combine the two pages
book = left_page.union(right_page)

# Export
book.val().exportStl("CoT_RS.stl")