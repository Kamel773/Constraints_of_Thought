import cadquery as cq
import math

# Dimensions
length = 0.46077
width = 0.75
height = 0.048077
angle_deg = 130  # obtuse angle between pages

# Draw first rectangle (left page)
page1 = cq.Workplane("XY").box(length, width, height)

# Position second rectangle (right page) adjacent to the first, sharing the long edge, then rotate it
# The shared edge is along the Y axis (long edge)
# Place the origin at the spine
spine_x = 0
spine_y = 0
spine_z = 0

# The center of the first page is offset by half its width to the left
page1_center = (-width/2, 0, height/2)

# The center of the second page will be rotated around the spine (Y axis) by (180 - angle_deg)
angle_rad = math.radians(180 - angle_deg)

# The center of the second page before rotation (to the right of the spine)
page2_offset = (width/2, 0, height/2)

# After rotation, compute page2's center
cos_a = math.cos(angle_rad)
sin_a = math.sin(angle_rad)
page2_center_rotated_x = page2_offset[0]*cos_a
page2_center_rotated_y = page2_offset[0]*sin_a
page2_center_rotated = (page2_center_rotated_x, page2_center_rotated_y, height/2)

# Create the second page, then rotate and move it
page2 = (
    cq.Workplane("XY")
    .box(length, width, height)
    .translate((width/2, 0, height/2))
    .rotate((0,0,0), (0,1,0), -(180 - angle_deg))
    .translate((0, 0, -height/2))
)

# Move the first page into position (centered on the left of the spine)
page1 = page1.translate((-width/2, 0, 0))

# Combine the two pages
result = page1.union(page2)

result.val().exportStl("MCTS_with_CoT.stl")